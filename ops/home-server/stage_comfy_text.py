"""Explicitly stage pinned Comfy text sources and verified Windows binaries.

Default is plan-only. No Python packages installed, engine launched, PM2
changed, model downloaded, or production Comfy directory accessed.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

import comfy_text_preflight as preflight

CHUNK = 1024 * 1024
RESERVE = 10 * 1024**3
MAX_EXPANDED = 4 * 1024**3
EXPECTED_NAMES = {
    "llama-b9957-bin-win-cuda-13.3-x64.zip",
    "cudart-llama-bin-win-cuda-13.3-x64.zip",
}


def validate_pins(config):
    preflight.validate_manifest(config)
    if config["comfy"]["repository"] != "https://github.com/Comfy-Org/ComfyUI":
        raise ValueError("unexpected Comfy repository")
    if config["node"]["repository"] != "https://github.com/Setmaster/comfyui-llamacpp":
        raise ValueError("unexpected node repository")
    if config["llama"]["repository"] != "https://github.com/ggml-org/llama.cpp":
        raise ValueError("unexpected binary publisher")
    for section in ("comfy", "node"):
        if not re.fullmatch(r"[a-f0-9]{40}", config[section]["commit"]):
            raise ValueError("source revision must be immutable")
    if config["llama"]["release"] != "b9957":
        raise ValueError("unexpected llama release")
    assets = config["llama"]["assets"]
    if len(assets) != 2 or {a["name"] for a in assets} != EXPECTED_NAMES:
        raise ValueError("expected matching CUDA 13.3 archives")
    for asset in assets:
        if not re.fullmatch(r"[a-f0-9]{64}", asset["sha256"]):
            raise ValueError("asset digest required")
        if type(asset["size"]) is not int or not 0 < asset["size"] < MAX_EXPANDED:
            raise ValueError("asset size invalid")


def archive_url(asset):
    return (
        "https://github.com/ggml-org/llama.cpp/releases/download/b9957/"
        + asset["name"]
    )


def write_verified(stream, destination, asset):
    digest = hashlib.sha256()
    size = 0
    with destination.open("xb") as output:
        while True:
            chunk = stream.read(CHUNK)
            if not chunk:
                break
            size += len(chunk)
            if size > asset["size"]:
                raise ValueError("archive exceeds pinned size")
            digest.update(chunk)
            output.write(chunk)
    if size != asset["size"] or digest.hexdigest() != asset["sha256"]:
        raise ValueError("archive size or SHA-256 mismatch")


def zip_member_path(name):
    path = PureWindowsPath(name)
    if (
        not path.parts
        or path.anchor
        or "\\" in name
        or any(
            part in {".", ".."}
            or part.endswith((".", " "))
            or ":" in part
            or PureWindowsPath(part).is_reserved()
            for part in path.parts
        )
    ):
        raise ValueError("unsafe archive path")
    return Path(*path.parts)


def extract_archive(archive, destination, budget):
    with zipfile.ZipFile(archive) as source:
        for member in source.infolist():
            relative = zip_member_path(member.filename)
            mode = member.external_attr >> 16
            if stat.S_ISLNK(mode):
                raise ValueError("archive symlinks are not allowed")
            target = destination / relative
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            budget -= member.file_size
            if budget < 0:
                raise ValueError("expanded archive exceeds safety limit")
            target.parent.mkdir(parents=True, exist_ok=True)
            with source.open(member) as entry, target.open("xb") as output:
                shutil.copyfileobj(entry, output, CHUNK)
    return budget


def assert_local_path(root, path):
    if not path.is_relative_to(root):
        raise ValueError("path outside isolated root")
    if path.resolve() != path:
        raise ValueError("refusing redirected staging path")


def git(*args, cwd):
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True,
        timeout=600,
    ).stdout.strip()


def stage_source(root, target, source):
    assert_local_path(root, target)
    if target.exists():
        if (
            git("rev-parse", "HEAD", cwd=target) != source["commit"]
            or git("remote", "get-url", "origin", cwd=target) != source["repository"]
            or git("status", "--porcelain", "--untracked-files=no", cwd=target)
        ):
            raise RuntimeError("existing source differs; refusing to change it")
        return "already pinned"
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".source-", dir=root) as temp:
        work = Path(temp) / "checkout"
        work.mkdir()
        git("init", cwd=work)
        git("remote", "add", "origin", source["repository"], cwd=work)
        git("fetch", "--depth=1", "origin", source["commit"], cwd=work)
        git("checkout", "--detach", "FETCH_HEAD", cwd=work)
        if git("rev-parse", "HEAD", cwd=work) != source["commit"]:
            raise RuntimeError("source checkout did not match pinned commit")
        # Windows rename refuses an existing destination.
        work.rename(target)
    return "staged"


def stage_binaries(root, target, assets):
    assert_local_path(root, target)
    if target.exists():
        # Never trust a prior partial installation or overwrite unknown DLLs.
        raise RuntimeError("binary directory already exists; inspect it before reuse")
    required = sum(a["size"] for a in assets) + MAX_EXPANDED + RESERVE
    if shutil.disk_usage(root).free < required:
        raise RuntimeError("insufficient D: space for archives and reserve")
    with tempfile.TemporaryDirectory(prefix=".llama-", dir=root) as temp:
        work = Path(temp)
        unpacked = work / "runtime"
        unpacked.mkdir()
        budget = MAX_EXPANDED
        for asset in assets:
            archive = work / asset["name"]
            with urllib.request.urlopen(archive_url(asset), timeout=60) as stream:
                write_verified(stream, archive, asset)
            budget = extract_archive(archive, unpacked, budget)
        if not (unpacked / "llama-server.exe").is_file():
            raise RuntimeError("verified archives did not contain expected server")
        (unpacked / "staging-receipt.json").write_text(
            json.dumps({"archives": assets, "launch_authorized": False}, indent=2),
            encoding="utf-8",
        )
        unpacked.rename(target)
    return "staged"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", action="store_true", help="explicitly fetch pinned files")
    args = parser.parse_args()
    config = json.loads(preflight.MANIFEST.read_text(encoding="utf-8"))
    validate_pins(config)
    if not args.stage:
        print(json.dumps({"plan": config, "launch_authorized": False}, indent=2))
        return 0
    if sys.platform != "win32":
        raise SystemExit("Physical staging is Windows-only.")
    root = Path(config["root"])
    assert_local_path(root, root)
    root.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(root).free < RESERVE + MAX_EXPANDED:
        raise RuntimeError("insufficient D: disk reserve")
    result = {}
    for section in ("comfy", "node"):
        entry = config[section]
        result[section] = stage_source(root, root / entry["directory"], entry)
    result["llama"] = stage_binaries(
        root, root / config["llama"]["directory"], config["llama"]["assets"]
    )
    result["launch_authorized"] = False
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
