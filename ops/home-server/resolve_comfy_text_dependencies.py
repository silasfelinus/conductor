"""Plan or explicitly resolve the pinned isolated Comfy text wheel set.

Never installs packages or starts an engine. Plan mode makes no host changes.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from lock_comfy_text_dependencies import PYTORCH_HOSTS, lock_report, canonical_name

ROOT = Path("D:/comfy-text-benchmark")
CORE_REQUIREMENTS = "ComfyUI/requirements.txt"
NODE_REQUIREMENTS = "ComfyUI/custom_nodes/comfyui-llamacpp/requirements.txt"
INPUT_BLOBS = {
    CORE_REQUIREMENTS: "942822a7aba4cc04b2c2386fa5e775712be45ecc",
    NODE_REQUIREMENTS: "d7a9cb4f36e284e54366bc581599be98be8dbfa6",
}
PINNED_PACKAGES = {
    "comfyui-frontend-package": "1.55.17",
    "comfyui-workflow-templates": "0.11.84",
    "comfyui-embedded-docs": "0.5.14",
    "comfy-kitchen": "0.2.37",
    "comfy-aimdo": "0.5.6",
}
TORCH_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+\+cu[0-9]{3}\Z")


def git_blob_id(data):
    # Match the upstream Git object ID, not a security hash for wheel bytes.
    normalized = data.replace(b"\r\n", b"\n")
    header = f"blob {len(normalized)}\0".encode("ascii")
    return hashlib.sha1(header + normalized, usedforsecurity=False).hexdigest()


def fixed_path(root, relative):
    if not root.is_absolute() or root.resolve() != root:
        raise ValueError("isolated root must be an unredirected absolute path")
    path = root / relative
    if not path.is_relative_to(root) or path.resolve() != path:
        raise ValueError("refusing redirected benchmark path")
    return path


def verified_inputs(root):
    for relative, expected in INPUT_BLOBS.items():
        path = fixed_path(root, relative)
        if git_blob_id(path.read_bytes()) != expected:
            raise ValueError("staged requirements do not match pinned upstream blob")
        yield path


def resolution_command(root, torch_version, report):
    if not TORCH_VERSION.fullmatch(torch_version):
        raise ValueError("explicit CUDA torch wheel version required")
    cuda = torch_version.split("+", 1)[1]
    return [
        str(root / "venv/Scripts/python.exe"),
        "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
        "--no-input", "--no-cache-dir", "install",
        "--dry-run", "--ignore-installed", "--only-binary=:all:",
        "--index-url", "https://pypi.org/simple",
        "--extra-index-url", f"https://download.pytorch.org/whl/{cuda}",
        "--report", str(report),
        "-r", str(root / CORE_REQUIREMENTS),
        "-r", str(root / NODE_REQUIREMENTS),
        f"torch=={torch_version}",
    ]


def validate_resolution(report, torch_version):
    locked = lock_report(report)
    packages = {
        canonical_name(row["metadata"]["name"]): row
        for row in report["install"]
    }
    for name, version in {**PINNED_PACKAGES, "torch": torch_version}.items():
        if name not in packages or packages[name]["metadata"]["version"] != version:
            raise ValueError(f"missing or mismatched pinned package: {name}")
    from urllib.parse import urlsplit
    if urlsplit(packages["torch"]["download_info"]["url"]).hostname not in PYTORCH_HOSTS:
        raise ValueError("torch must come from the official PyTorch wheel host")
    return locked


def verify_interpreter(root, env):
    python = fixed_path(root, "venv/Scripts/python.exe")
    probe = subprocess.run(
        [str(python), "-I", "-c",
         "import json,platform,sys; print(json.dumps({"
         "'version': platform.python_version(), 'machine': platform.machine(), "
         "'prefix': sys.prefix, 'base': sys.base_prefix, "
         "'implementation': sys.implementation.name}))"],
        check=True, capture_output=True, text=True, timeout=30, env=env,
        cwd=root,
    )
    result = json.loads(probe.stdout)
    if (
        result["version"] != "3.13.7"
        or result["machine"].lower() != "amd64"
        or result["implementation"] != "cpython"
        or Path(result["prefix"]).resolve() != root / "venv"
        or result["prefix"] == result["base"]
    ):
        raise ValueError("expected dedicated native Windows CPython 3.13.7 venv")


def resolve(root, torch_version):
    if sys.platform != "win32":
        raise ValueError("physical resolution is native Windows only")
    list(verified_inputs(root))
    env = {key: value for key, value in os.environ.items()
           if not key.upper().startswith(("PIP_", "PYTHON"))}
    env["PIP_CONFIG_FILE"] = os.devnull
    verify_interpreter(root, env)
    target = Path(tempfile.mkdtemp(prefix="dependency-resolution-", dir=root))
    report_path = target / "pip-report.json"
    args = resolution_command(root, torch_version, report_path)
    subprocess.run(args, check=True, timeout=3600, env=env, cwd=root)
    report = json.loads(report_path.read_text(encoding="utf-8"))
    lock = validate_resolution(report, torch_version)
    (target / "requirements.lock").write_text(lock, encoding="utf-8")
    (target / "resolution-inputs.json").write_text(
        json.dumps({"requirements_blobs": INPUT_BLOBS, "torch": torch_version,
                    "pip_version": report.get("pip_version"),
                    "install_authorized": False}, indent=2) + "\n",
        encoding="utf-8",
    )
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--torch", required=True,
                        help="exact official CUDA wheel version, after driver verification")
    parser.add_argument("--resolve", action="store_true",
                        help="explicitly perform pip dry-run; may download wheel metadata")
    args = parser.parse_args()
    if not args.resolve:
        print(json.dumps({
            "command": resolution_command(ROOT, args.torch, ROOT / "pip-report.json"),
            "requirements_blobs": INPUT_BLOBS,
            "install_authorized": False,
        }, indent=2))
        return 0
    print(resolve(ROOT, args.torch))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
