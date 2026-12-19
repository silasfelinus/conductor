"""List installed lip-sync and avatar-motion engines by name; read-only.

Walks a ComfyUI install for custom node folders and model files whose names
match known talking-head, lip-sync or motion-retargeting engines. Records
names, sizes and whether a license file is present. Never opens model
weights, never reads files other than a license's first line, never starts
ComfyUI or the GPU, and never downloads anything.
"""
import argparse
import json
import os
import re
from pathlib import Path

ENGINES = {
    "musetalk": re.compile(r"muse[\s_-]?talk", re.I),
    "liveportrait": re.compile(r"live[\s_-]?portrait", re.I),
    "wav2lip": re.compile(r"wav2lip", re.I),
    "sadtalker": re.compile(r"sad[\s_-]?talker", re.I),
    "echomimic": re.compile(r"echo[\s_-]?mimic", re.I),
    "hallo": re.compile(r"(^|[^a-z])hallo([^a-z]|$)", re.I),
    "latentsync": re.compile(r"latent[\s_-]?sync", re.I),
    "fantasytalking": re.compile(r"fantasy[\s_-]?talking", re.I),
    "sonic": re.compile(r"(^|[^a-z])sonic([^a-z]|$)", re.I),
    "wan": re.compile(r"(^|[^a-z])wan[\s_-]?2", re.I),
    "vace": re.compile(r"(^|[^a-z])vace([^a-z]|$)", re.I),
}
MODEL_SUFFIXES = {".safetensors", ".ckpt", ".pth", ".pt", ".bin", ".onnx", ".gguf"}
LICENSE_NAMES = ("license", "license.md", "license.txt", "copying")
MAX_ENTRIES = 4096
MAX_DEPTH = 6


def engines_for(name):
    return sorted(key for key, pattern in ENGINES.items() if pattern.search(name))


def license_line(folder):
    for child in sorted(folder.iterdir(), key=lambda path: path.name.lower()):
        if child.is_file() and child.name.lower() in LICENSE_NAMES:
            try:
                with child.open(encoding="utf-8", errors="replace") as handle:
                    for line in handle:
                        if line.strip():
                            return line.strip()[:160]
            except OSError:
                return "unreadable"
            return "empty"
    return None


def custom_nodes(root):
    folder = root / "custom_nodes"
    if not folder.is_dir():
        return None
    found = []
    for child in sorted(folder.iterdir(), key=lambda path: path.name.lower()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        matched = engines_for(child.name)
        if matched:
            found.append({
                "name": child.name,
                "engines": matched,
                "disabled": child.name.endswith(".disabled"),
                "license": license_line(child),
            })
    return found


def model_files(folder):
    if not folder.is_dir():
        return None, False
    found = []
    truncated = False
    base_depth = len(folder.parts)
    for current, directories, files in os.walk(folder, followlinks=False):
        current_path = Path(current)
        if len(current_path.parts) - base_depth >= MAX_DEPTH:
            directories[:] = []
        directories[:] = sorted(name for name in directories if not name.startswith("."))
        relative_dir = current_path.relative_to(folder)
        for name in sorted(files):
            path = current_path / name
            if path.suffix.lower() not in MODEL_SUFFIXES:
                continue
            relative = (relative_dir / name).as_posix()
            matched = engines_for(relative)
            if not matched:
                continue
            if len(found) >= MAX_ENTRIES:
                truncated = True
                break
            try:
                size = path.stat().st_size
            except OSError:
                size = None
            found.append({"path": relative, "engines": matched, "bytes": size})
        if truncated:
            break
    return found, truncated


def inventory(root, models_root=None):
    root = Path(root)
    if not root.is_dir():
        raise ValueError("ComfyUI folder not found")
    nodes = custom_nodes(root)
    models, truncated = model_files(Path(models_root) if models_root else root / "models")
    engines = sorted({
        engine
        for entry in (nodes or []) + (models or [])
        for engine in entry["engines"]
    })
    return {
        "customNodesFolder": nodes is not None,
        "modelsFolder": models is not None,
        "customNodes": nodes or [],
        "models": models or [],
        "modelListComplete": models is not None and not truncated,
        "enginesSeen": engines,
        "note": "Names only. A missing engine is not installed or not found under this folder; nothing here verifies license terms, quality or runtime fit.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comfy_root", type=Path, help="ComfyUI folder that holds custom_nodes and models")
    parser.add_argument("--models", type=Path, help="model folder when it lives outside ComfyUI, such as the shared ai share")
    args = parser.parse_args()
    print(json.dumps(inventory(args.comfy_root, args.models), indent=2))


if __name__ == "__main__":
    main()
