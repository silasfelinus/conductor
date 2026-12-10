"""Read-only checks for the isolated ComfyUI text benchmark candidate.

No dependency installs, service starts, GPU allocations, or production changes.
A clean report is staging evidence only, never permission to run inference.
"""
import json
from pathlib import Path, PureWindowsPath
import re
import sys

MANIFEST = Path(__file__).with_name("comfy-text-benchmark.json")


def windows_key(value):
    return str(PureWindowsPath(value)).casefold()


def safe_child(root, value):
    child = PureWindowsPath(value)
    if child.anchor or ".." in child.parts or not child.parts:
        raise ValueError("staging path must stay within benchmark root")
    return PureWindowsPath(root) / child


def validate_manifest(config):
    root = PureWindowsPath(config["root"])
    if windows_key(root) != windows_key("D:/comfy-text-benchmark"):
        raise ValueError("benchmark root must be dedicated local D: directory")
    if windows_key(config["production_comfy"]) != windows_key("D:/comfy/comfy-fast"):
        raise ValueError("unexpected production ComfyUI root")
    if windows_key(config["gguf"]) != windows_key("D:/language-models/gguf"):
        raise ValueError("GGUF root must use the verified local staging directory")
    if config["launch_enabled"] is not False:
        raise ValueError("this preflight must never enable inference")
    for engine in ("comfy", "llama"):
        if config[engine]["host"] != "127.0.0.1":
            raise ValueError("benchmark endpoints must bind only to loopback")
    if (config["comfy"]["port"], config["llama"]["port"]) != (8190, 8191):
        raise ValueError("benchmark ports must not overlap production services")
    if config["context"] != 4096 or config["parallel"] != 1:
        raise ValueError("expected matched initial context and serial inference")
    if not re.fullmatch(r"[0-9a-f]{40}", config["node"]["commit"]):
        raise ValueError("custom node revision must be pinned")
    for item in ("comfy", "python", "node", "llama"):
        safe_child(root, config[item]["directory"])
    safe_child(root, config["llama"]["binary"])


def inventory(config, exists):
    """Return presence facts only; existence is not integrity verification."""
    validate_manifest(config)
    root = PureWindowsPath(config["root"])
    paths = {
        "comfy_main": safe_child(root, config["comfy"]["directory"]) / "main.py",
        "isolated_python": safe_child(root, config["python"]["directory"]) / "Scripts/python.exe",
        "custom_node": safe_child(root, config["node"]["directory"]) / "__init__.py",
        "llama_server": safe_child(root, config["llama"]["binary"]),
        "gguf_directory": PureWindowsPath(config["gguf"]),
    }
    present = {name: bool(exists(path)) for name, path in paths.items()}
    return {
        "candidate_versions": {
            "comfy": config["comfy"]["version"],
            "python": config["python"]["version"],
            "node": config["node"]["version"],
            "node_commit": config["node"]["commit"],
            "llama": config["llama"]["release"],
        },
        "presence": present,
        "all_paths_present": all(present.values()),
        "integrity_verified": False,
        "launch_authorized": False,
        "next": "Verify exact revisions, package hashes, Python lock and GPU lease before launch.",
    }


def main():
    if sys.platform != "win32":
        raise SystemExit("Run host inventory only on Windows Ferngrotto.")
    config = json.loads(MANIFEST.read_text(encoding="utf-8"))
    report = inventory(config, lambda path: Path(path).exists())
    print(json.dumps(report, indent=2))
    return 0 if report["all_paths_present"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
