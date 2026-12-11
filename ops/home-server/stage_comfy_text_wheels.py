"""Stage the exact hash-locked wheel set, without installing or launching.

Plan-only by default. Explicit --stage is restricted to the isolated Windows D:
tree. Only URLs from the validated pip resolution report are fetched.
"""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import shutil
import sys
import tempfile
import urllib.request
from urllib.parse import unquote, urlsplit

from lock_comfy_text_dependencies import wheel_filename
from resolve_comfy_text_dependencies import (
    ROOT, INPUT_BLOBS, TORCH_VERSION, fixed_path, validate_resolution,
)

CHUNK = 1024 * 1024
RESERVE = 10 * 1024**3
MAX_WHEEL = 8 * 1024**3
MAX_TOTAL = 32 * 1024**3


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("wheel redirect rejected")


def entries(report):
    result = []
    names = set()
    for item in report["install"]:
        info = item["download_info"]
        url = info["url"]
        wheel_filename(url)
        filename = unquote(urlsplit(url).path.rsplit("/", 1)[-1])
        if (
            not re.fullmatch(r"[A-Za-z0-9_.+!-]+\.whl", filename)
            or PureWindowsPath(filename).is_reserved()
            or filename.casefold() in names
        ):
            raise ValueError("unsafe or duplicate wheel name")
        names.add(filename.casefold())
        result.append({
            "filename": filename, "url": url,
            "sha256": info["archive_info"]["hashes"]["sha256"],
        })
    return sorted(result, key=lambda row: row["filename"])


def read_resolution(root, run_name):
    if not re.fullmatch(r"dependency-resolution-[A-Za-z0-9_-]+", run_name):
        raise ValueError("select an existing isolated resolution directory")
    run = fixed_path(root, run_name)
    inputs = json.loads(fixed_path(root, f"{run_name}/resolution-inputs.json")
                        .read_text(encoding="utf-8"))
    torch = inputs.get("torch")
    if (
        inputs.get("requirements_blobs") != INPUT_BLOBS
        or inputs.get("install_authorized") is not False
        or not isinstance(torch, str)
        or not TORCH_VERSION.fullmatch(torch)
    ):
        raise ValueError("resolution input receipt does not match pinned setup")
    report = json.loads(fixed_path(root, f"{run_name}/pip-report.json")
                        .read_text(encoding="utf-8"))
    expected = validate_resolution(report, torch)
    actual = fixed_path(root, f"{run_name}/requirements.lock").read_text(encoding="utf-8")
    if actual != expected:
        raise ValueError("saved lock does not match original resolution report")
    return run, entries(report), expected


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(CHUNK):
            digest.update(chunk)
    return digest.hexdigest()


def write_wheel(stream, path, expected, budget, free_space):
    digest = hashlib.sha256()
    size = 0
    with path.open("xb") as output:
        while chunk := stream.read(CHUNK):
            size += len(chunk)
            if size > MAX_WHEEL or size > budget:
                raise ValueError("wheel download exceeds staging budget")
            if free_space() < RESERVE + len(chunk):
                raise ValueError("insufficient free space for wheel staging reserve")
            output.write(chunk)
            digest.update(chunk)
    if not size or digest.hexdigest() != expected:
        raise ValueError("wheel SHA-256 mismatch")
    return size


def verify_wheelhouse(directory, rows):
    if directory.resolve() != directory or not directory.is_dir():
        raise ValueError("wheelhouse path missing or redirected")
    expected = {row["filename"] for row in rows}
    actual = {path.name for path in directory.iterdir()}
    if actual != expected:
        raise ValueError("wheelhouse has missing or unexpected files")
    total = 0
    for row in rows:
        path = directory / row["filename"]
        if path.resolve() != path or not path.is_file():
            raise ValueError("wheel file is missing or redirected")
        size = path.stat().st_size
        total += size
        if not 0 < size <= MAX_WHEEL or total > MAX_TOTAL:
            raise ValueError("wheelhouse exceeds size budget")
        if sha256_file(path) != row["sha256"]:
            raise ValueError("wheel SHA-256 mismatch")
    return total


def stage(root, run, rows, opener=None):
    target = fixed_path(root, f"{run.name}/wheelhouse")
    if target.exists():
        return verify_wheelhouse(target, rows)
    free_space = lambda: shutil.disk_usage(root).free
    if free_space() <= RESERVE:
        raise ValueError("insufficient free space for wheel staging reserve")
    opener = opener or urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect(),
    ).open
    with tempfile.TemporaryDirectory(prefix=".wheels-", dir=run) as temp:
        directory = Path(temp) / "wheelhouse"
        directory.mkdir()
        total = 0
        for row in rows:
            # Check again immediately before the network operation.
            wheel_filename(row["url"])
            with opener(row["url"], timeout=60) as source:
                total += write_wheel(
                    source, directory / row["filename"], row["sha256"],
                    MAX_TOTAL - total, free_space,
                )
        verify_wheelhouse(directory, rows)
        # Native Windows rename is no-overwrite; never replace an existing set.
        directory.rename(target)
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resolution", help="dependency-resolution-... directory name")
    parser.add_argument("--stage", action="store_true", help="explicitly fetch wheels")
    args = parser.parse_args()
    if sys.platform != "win32":
        raise ValueError("isolated wheelhouse staging requires native Windows")
    run, rows, lock = read_resolution(ROOT, args.resolution)
    plan = {
        "root": str(ROOT), "resolution": run.name,
        "wheel_count": len(rows),
        "lock_sha256": hashlib.sha256(lock.encode("utf-8")).hexdigest(),
        "install_authorized": False,
    }
    if args.stage:
        plan["verified_bytes"] = stage(ROOT, run, rows)
        plan["wheelhouse"] = str(run / "wheelhouse")
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
