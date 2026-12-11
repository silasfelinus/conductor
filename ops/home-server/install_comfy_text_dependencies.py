"""Verify and optionally install the isolated, hash-locked Comfy text venv.

Default is read-only planning. No engine import, launch, inference or service
changes. A failed or partial installation is deliberately not repaired here.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

from lock_comfy_text_dependencies import canonical_name
from resolve_comfy_text_dependencies import (
    ROOT, fixed_path, verified_inputs, verify_interpreter,
)
from stage_comfy_text_wheels import read_resolution, verify_wheelhouse, RESERVE

BOOTSTRAP = {"pip", "setuptools", "wheel"}
MAX_EXPANDED = 64 * 1024**3


def locked_versions(lock):
    result = {}
    for line in lock.splitlines():
        pin, _, _digest = line.partition(" --hash=sha256:")
        name, version = pin.split("==", 1)
        result[canonical_name(name)] = version
    return result


def package_versions(payload):
    if not isinstance(payload, list):
        raise ValueError("invalid package inventory")
    result = {}
    for row in payload:
        name = canonical_name(row["name"])
        version = row["version"]
        if name in result or not isinstance(version, str):
            raise ValueError("ambiguous package inventory")
        result[name] = version
    return result


def verify_packages(installed, expected):
    if set(installed) - set(expected) - BOOTSTRAP:
        raise ValueError("unexpected packages in isolated environment")
    if any(installed.get(name) != version for name, version in expected.items()):
        raise ValueError("installed versions do not match the verified lock")


def pip_command(root, *args):
    return [
        str(root / "venv/Scripts/python.exe"), "-I", "-m", "pip",
        "--isolated", "--disable-pip-version-check", "--no-input",
        "--no-cache-dir", *args,
    ]


def install_command(root, run):
    return pip_command(
        root, "install", "--no-index", "--no-deps", "--require-hashes",
        "--only-binary=:all:", "--no-compile",
        "--find-links", str(run / "wheelhouse"),
        "-r", str(run / "requirements.lock"),
    )


def environment():
    env = {key: value for key, value in os.environ.items()
           if not key.upper().startswith(("PIP_", "PYTHON"))}
    env["PIP_CONFIG_FILE"] = os.devnull
    return env


def inventory(root, env, runner=subprocess.run):
    proc = runner(pip_command(root, "list", "--local", "--format=json"),
                  cwd=root, env=env, check=True, capture_output=True,
                  text=True, timeout=60)
    return package_versions(json.loads(proc.stdout))


def expanded_bytes(wheelhouse, rows):
    size = 0
    for row in rows:
        with zipfile.ZipFile(wheelhouse / row["filename"]) as archive:
            size += sum(member.file_size for member in archive.infolist())
        if size > MAX_EXPANDED:
            raise ValueError("expanded wheel size exceeds installation budget")
    return size


def inspect(root, run_name):
    list(verified_inputs(root))
    run, rows, lock = read_resolution(root, run_name)
    wheelhouse = fixed_path(root, f"{run_name}/wheelhouse")
    compressed = verify_wheelhouse(wheelhouse, rows)
    expanded = expanded_bytes(wheelhouse, rows)
    env = environment()
    verify_interpreter(root, env)
    return run, rows, lock, compressed, expanded, env


def install(root, run_name, runner=subprocess.run):
    run, rows, lock, compressed, expanded, env = inspect(root, run_name)
    marker = fixed_path(root, "venv/.kr-comfy-text-install-started")
    receipt = fixed_path(root, "venv/.kr-comfy-text-install-receipt.json")
    if marker.exists() or receipt.exists():
        raise ValueError("prior install attempt exists; inspect rather than overwrite")
    if set(inventory(root, env, runner)) - BOOTSTRAP:
        raise ValueError("installation requires a fresh dedicated venv")
    if shutil.disk_usage(root).free < expanded + compressed + RESERVE:
        raise ValueError("insufficient D: free space for installation reserve")
    # Reserve this venv once, even if pip or the machine fails. No automatic
    # retry over an unknown partial environment.
    with marker.open("x", encoding="utf-8") as handle:
        handle.write(run.name + "\n")
    verify_wheelhouse(fixed_path(root, f"{run_name}/wheelhouse"), rows)
    runner(install_command(root, run), cwd=root, env=env, check=True, timeout=3600)
    runner(pip_command(root, "check"), cwd=root, env=env, check=True, timeout=120)
    installed = inventory(root, env, runner)
    expected = locked_versions(lock)
    verify_packages(installed, expected)
    result = {
        "resolution": run.name,
        "lock_sha256": hashlib.sha256(lock.encode("utf-8")).hexdigest(),
        "verified_packages": len(expected),
        "verified_wheel_bytes": compressed,
        "pip_check_passed": True,
        "engine_launch_authorized": False,
        "gpu_tested": False,
    }
    with receipt.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2)
        handle.write("\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resolution", help="existing dependency-resolution directory")
    parser.add_argument("--install", action="store_true",
                        help="explicitly install into fresh isolated D: venv")
    args = parser.parse_args()
    if sys.platform != "win32":
        raise ValueError("isolated installation requires native Windows")
    if args.install:
        result = install(ROOT, args.resolution)
    else:
        run, rows, lock, compressed, expanded, _ = inspect(ROOT, args.resolution)
        result = {
            "resolution": run.name, "wheel_count": len(rows),
            "verified_wheel_bytes": compressed, "expanded_bytes": expanded,
            "lock_sha256": hashlib.sha256(lock.encode("utf-8")).hexdigest(),
            "command": install_command(ROOT, run),
            "install_executed": False, "engine_launch_authorized": False,
        }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
