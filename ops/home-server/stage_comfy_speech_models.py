"""Stage or verify pinned Qwen speech snapshots without touching live ComfyUI.

Default is plan-only. The explicit Windows staging mode downloads public
model bytes into the isolated D: root; it never starts an engine, installs
packages, contacts Kind Robots, claims a job or changes PM2.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
import urllib.parse
import urllib.request

from comfy_speech_benchmark import MODELS, NODE_COMMIT

ROOT = Path("D:/comfy-speech-benchmark")
MODEL_SUBDIR = Path("models/TTS/Qwen3-TTS")
# These are the existing engine trees recorded in the text-generation handoff.
KNOWN_ROOTS = (ROOT, Path("D:/comfy/comfy-fast"), Path("D:/comfy-text-benchmark/ComfyUI"))
CHUNK = 1024 * 1024
RESERVE = 10 * 1024**3
MAX_SNAPSHOT_BYTES = 6 * 1024**3
MAX_MANIFEST_BYTES = 256 * 1024
REQUIRED = frozenset({
    ".gitattributes", "README.md", "config.json", "generation_config.json",
    "merges.txt", "model.safetensors", "preprocessor_config.json",
    "tokenizer_config.json", "vocab.json", "speech_tokenizer/config.json",
    "speech_tokenizer/configuration.json", "speech_tokenizer/model.safetensors",
    "speech_tokenizer/preprocessor_config.json",
})
WEIGHTS = {"model.safetensors", "speech_tokenizer/model.safetensors"}


class HttpsOnlyRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urlsplit(newurl)
        if target.scheme != "https" or target.username or target.password:
            raise ValueError("refusing non-HTTPS or credential-bearing redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def public_open(url):
    # No credentials, token, auth header or user-specific metadata.
    if urllib.parse.urlsplit(url).hostname != "huggingface.co":
        raise ValueError("unexpected initial model publisher")
    request = urllib.request.Request(url, headers={"Accept-Encoding": "identity"})
    return urllib.request.build_opener(HttpsOnlyRedirect()).open(request, timeout=60)


def read_manifest(size, opener=public_open):
    pin = MODELS[size]
    url = ("https://huggingface.co/api/models/" + pin["repo"] + "/tree/" +
           pin["revision"] + "?recursive=true&expand=false")
    with opener(url) as response:
        raw = response.read(MAX_MANIFEST_BYTES + 1)
        if len(raw) > MAX_MANIFEST_BYTES or response.headers.get("Link"):
            raise ValueError("unexpected or paginated pinned model tree")
    return validate_manifest(size, json.loads(raw))


def validate_manifest(size, entries):
    if not isinstance(entries, list) or len(entries) > 20:
        raise ValueError("invalid pinned model tree")
    result = {}
    for row in entries:
        if not isinstance(row, dict):
            raise ValueError("invalid tree entry")
        name = row.get("path")
        if row.get("type") == "directory" and name == "speech_tokenizer":
            continue
        if row.get("type") != "file" or name not in REQUIRED or name in result:
            raise ValueError("unexpected or duplicate pinned model file")
        length = row.get("size")
        if type(length) is not int or not 0 < length <= MAX_SNAPSHOT_BYTES:
            raise ValueError("invalid file size")
        lfs = row.get("lfs")
        if name in WEIGHTS:
            if not isinstance(lfs, dict) or lfs.get("size") != length:
                raise ValueError("missing pinned weight metadata")
            digest = lfs.get("oid")
            algorithm = "sha256"
            if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
                raise ValueError("missing weight SHA-256")
        else:
            if lfs is not None:
                raise ValueError("unexpected LFS metadata for tokenizer/config")
            digest = row.get("oid")
            algorithm = "git-blob-sha1"
            if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{40}", digest):
                raise ValueError("missing pinned Git blob ID")
        result[name] = {"size": length, "digest": digest, "algorithm": algorithm}
    if set(result) != REQUIRED:
        raise ValueError("incomplete model tree")
    if result["model.safetensors"]["digest"] != MODELS[size]["weight_sha256"]:
        raise ValueError("upstream main-weight hash differs from committed pin")
    if sum(item["size"] for item in result.values()) > MAX_SNAPSHOT_BYTES:
        raise ValueError("model snapshot exceeds staging budget")
    return result


def file_hasher(spec):
    if spec["algorithm"] == "sha256":
        return hashlib.sha256()
    digest = hashlib.sha1(usedforsecurity=False)
    digest.update(f"blob {spec['size']}".encode() + bytes([0]))
    return digest


def verify_stream(stream, spec, output=None):
    digest = file_hasher(spec)
    length = 0
    while chunk := stream.read(CHUNK):
        length += len(chunk)
        if length > spec["size"]:
            raise ValueError("download exceeds pinned file size")
        digest.update(chunk)
        if output is not None:
            output.write(chunk)
    if length != spec["size"] or digest.hexdigest() != spec["digest"]:
        raise ValueError("file length or content digest mismatch")


def assert_plain_path(path):
    # On Windows also reject junctions and any other reparse point, including
    # an existing parent that redirects the apparently isolated root.
    for part in (path, *path.parents):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError("redirected staging path")


def verify_snapshot(target, manifest):
    assert_plain_path(target)
    if not target.is_dir():
        raise ValueError("model snapshot missing")
    actual = set()
    for folder, directories, files in os.walk(target, followlinks=False):
        for name in directories:
            child = Path(folder) / name
            assert_plain_path(child)
            if child.relative_to(target).as_posix() != "speech_tokenizer":
                raise ValueError("unexpected model directory")
        for name in files:
            child = Path(folder) / name
            assert_plain_path(child)
            if not stat.S_ISREG(child.lstat().st_mode):
                raise ValueError("unexpected special file")
            actual.add(child.relative_to(target).as_posix())
    if actual != set(manifest):
        raise ValueError("incomplete or unexpected staged model files")
    for name, spec in sorted(manifest.items()):
        with (target / name).open("rb") as stream:
            verify_stream(stream, spec)
    return True


def existing_snapshots(size, roots):
    """Bounded, read-only inventory; no recursive drive scan or model load."""
    name = MODELS[size]["repo"].split("/")[-1]
    found = []
    for root in roots:
        target = root / MODEL_SUBDIR / name
        assert_plain_path(target)
        if target.exists():
            found.append(target)
    return found


def reuse_snapshot(size, roots, manifest):
    """An existing complete snapshot wins. Never download around corrupt data."""
    candidates = existing_snapshots(size, roots)
    for target in candidates:
        try:
            verify_snapshot(target, manifest)
        except (OSError, ValueError):
            continue
        return target
    if candidates:
        raise ValueError("existing speech snapshot requires review; refusing duplicate download")
    return None


def stage_snapshot(size, root, manifest, opener=public_open, disk_usage=shutil.disk_usage):
    pin = MODELS[size]
    assert_plain_path(root)
    model_root = root / MODEL_SUBDIR
    target = model_root / pin["repo"].split("/")[-1]
    assert_plain_path(target)
    if target.exists():
        verify_snapshot(target, manifest)
        return "already verified"
    model_root.mkdir(parents=True, exist_ok=True)
    total = sum(row["size"] for row in manifest.values())
    if disk_usage(model_root).free < total + RESERVE:
        raise ValueError("insufficient staging disk space plus reserve")
    with tempfile.TemporaryDirectory(prefix=".speech-stage-", dir=model_root) as temp:
        pending = Path(temp) / "snapshot"
        pending.mkdir()
        for name, spec in sorted(manifest.items()):
            destination = pending / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            url = ("https://huggingface.co/" + pin["repo"] + "/resolve/" +
                   pin["revision"] + "/" + urllib.parse.quote(name, safe="/"))
            with opener(url) as stream, destination.open("xb") as output:
                verify_stream(stream, spec, output)
        verify_snapshot(pending, manifest)
        assert_plain_path(target)
        if target.exists():
            raise ValueError("model destination appeared during staging")
        pending.rename(target)
    return "staged and verified"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--stage", action="store_true", help="download pinned public snapshots")
    mode.add_argument("--verify", action="store_true", help="fetch pinned tree metadata, verify existing snapshots only")
    mode.add_argument("--inventory", action="store_true", help="list known local model directories without network or hashing")
    parser.add_argument("--authorize-staging", default="", help="owner authorization for isolated model downloads")
    parser.add_argument("--size", choices=["0.6B", "1.7B", "both"], default="both")
    args = parser.parse_args(argv)
    sizes = list(MODELS) if args.size == "both" else [args.size]
    report = {"root": str(ROOT), "nodeRevision": NODE_COMMIT, "models": [],
              "gpuTrialVerified": False, "workerReady": False,
              "productionModified": False}
    if not (args.stage or args.verify or args.inventory):
        report["models"] = [MODELS[size] for size in sizes]
        report["mode"] = "plan"
        print(json.dumps(report, indent=2))
        return 0
    if sys.platform != "win32":
        print("Staging and host verification require Ferngrotto native Windows.", file=sys.stderr)
        return 2
    if args.stage and not args.authorize_staging.strip():
        print("Explicit owner authorization for model downloads is required.", file=sys.stderr)
        return 2
    report["mode"] = "inventory" if args.inventory else "stage" if args.stage else "verify"
    try:
        for size in sizes:
            if args.inventory:
                candidates = existing_snapshots(size, KNOWN_ROOTS)
                report["models"].append({"size": size, "revision": MODELS[size]["revision"],
                                         "candidates": [str(path) for path in candidates],
                                         "outcome": "present-unverified" if candidates else "not-found-in-known-roots"})
                continue
            manifest = read_manifest(size)
            target = reuse_snapshot(size, KNOWN_ROOTS, manifest)
            if target is not None:
                outcome = "existing snapshot verified; reuse without downloading"
            elif args.stage:
                outcome = stage_snapshot(size, ROOT, manifest)
                target = ROOT / MODEL_SUBDIR / MODELS[size]["repo"].split("/")[-1]
            else:
                raise ValueError("speech snapshot not found in known roots")
            report["models"].append({"size": size, "revision": MODELS[size]["revision"],
                                     "files": len(manifest), "bytes": sum(r["size"] for r in manifest.values()),
                                     "path": str(target), "outcome": outcome})
    except (OSError, ValueError, KeyError, TypeError) as error:
        report["error"] = type(error).__name__
        # Do not print HTTP errors or signed redirect URLs.
        print(json.dumps(report, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
