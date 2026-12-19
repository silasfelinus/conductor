"""Convert a Windows pip dry-run report into hash-locked requirements.

Offline validation only: no dependency resolution, installation or inference.
"""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

PYTHON_VERSION = "3.13.7"
# The official PyTorch index (download.pytorch.org/whl/...) links its wheel
# files to its own R2 CDN host, observed for torch 2.15.0+cu132 on 2026-12-11.
PYTORCH_HOSTS = {"download.pytorch.org", "download-r2.pytorch.org"}
ALLOWED_HOSTS = {"files.pythonhosted.org", *PYTORCH_HOSTS}
PACKAGE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\Z")
VERSION = re.compile(r"[0-9][A-Za-z0-9.!+_-]*\Z")
SHA256 = re.compile(r"[a-f0-9]{64}\Z")


def canonical_name(name):
    if not isinstance(name, str) or not PACKAGE.fullmatch(name):
        raise ValueError("invalid package name")
    return re.sub(r"[-_.]+", "-", name).lower()


def wheel_filename(url):
    if not isinstance(url, str):
        raise ValueError("missing wheel URL")
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or parsed.hostname not in ALLOWED_HOSTS
        or parsed.username is not None
        or parsed.password is not None
        or parsed.port not in (None, 443)
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("unapproved wheel source")
    filename = unquote(parsed.path.rsplit("/", 1)[-1])
    if not filename.endswith(".whl") or "/" in filename or "\\" in filename:
        raise ValueError("binary wheels only")
    parts = filename[:-4].split("-")
    if len(parts) not in (5, 6):
        raise ValueError("invalid wheel filename")
    if not set(parts[-1].split(".")).issubset({"any", "win_amd64"}):
        raise ValueError("wheel is not for Windows x64")
    # Conservative CPython 3.13 tags. Accept pure Python wheels, native
    # cp313 wheels, and stable ABI wheels built for supported earlier CPython.
    compatible = False
    for python in parts[-3].split("."):
        for abi in parts[-2].split("."):
            if python in {"py3", "py313"} and abi == "none":
                compatible = True
            if python == "cp313" and abi in {"cp313", "abi3", "none"}:
                compatible = True
            match = re.fullmatch(r"cp3([0-9]+)", python)
            if match and 2 <= int(match.group(1)) <= 13 and abi == "abi3":
                compatible = True
    if not compatible:
        raise ValueError("wheel ABI is not compatible with CPython 3.13")
    return parts


def lock_report(report, required=("torch", "comfyui-frontend-package")):
    if not isinstance(report, dict) or report.get("version") != "1":
        raise ValueError("expected pip installation report format 1")
    env = report.get("environment")
    if (
        not isinstance(env, dict)
        or env.get("python_full_version") != PYTHON_VERSION
        or env.get("implementation_name") != "cpython"
        or env.get("sys_platform") != "win32"
        or str(env.get("platform_machine", "")).lower() != "amd64"
    ):
        raise ValueError("report must target native Windows x64 CPython 3.13.7")
    installs = report.get("install")
    if not isinstance(installs, list) or not installs:
        raise ValueError("empty dependency resolution")

    locked = {}
    for item in installs:
        if not isinstance(item, dict):
            raise ValueError("invalid package report entry")
        if item.get("is_direct") is not False or item.get("is_yanked") is not False:
            raise ValueError("direct and yanked dependencies are not accepted")
        metadata = item.get("metadata")
        info = item.get("download_info")
        if not isinstance(metadata, dict) or not isinstance(info, dict):
            raise ValueError("missing dependency metadata")
        name = canonical_name(metadata.get("name"))
        version = metadata.get("version")
        if not isinstance(version, str) or not VERSION.fullmatch(version):
            raise ValueError("invalid package version")
        if name in locked:
            raise ValueError("duplicate dependency in resolution")
        parts = wheel_filename(info.get("url"))
        if canonical_name(parts[0]) != name or parts[1] != version:
            raise ValueError("wheel does not match reported name and version")
        archive = info.get("archive_info")
        hashes = archive.get("hashes") if isinstance(archive, dict) else None
        digest = hashes.get("sha256") if isinstance(hashes, dict) else None
        if not isinstance(digest, str) or not SHA256.fullmatch(digest):
            raise ValueError("every wheel needs a full SHA-256 hash")
        locked[name] = f"{name}=={version} --hash=sha256:{digest}"

    if not set(required).issubset(locked):
        raise ValueError("missing core dependencies: " + ", ".join(sorted(set(required) - set(locked))))
    return "\n".join(locked[name] for name in sorted(locked)) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="pip --dry-run --report JSON")
    args = parser.parse_args()
    print(lock_report(json.loads(args.report.read_text(encoding="utf-8"))), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
