"""Read-only Character Foundry inventory; never opens checkpoint or image files."""
import argparse
import json
import re
from pathlib import Path

EXTENSIONS = {".safetensors", ".ckpt", ".gguf"}
EVIDENCE = {
    "reference": {"unknown", "canonical-private", "canonical-public"},
    "model": {"unknown", "absent", "local-glb", "catalog-glb"},
    "rig": {"unknown", "absent", "verified"},
    "authorization": {"unknown", "absent", "private", "public"},
    "runtime_evidence": {"none", "fixture", "production"},
    "rights": {"unknown", "owner", "licensed"},
}
HANDLE = re.compile(r"(?:npc|player|household|pet|performer)-[0-9]{2,4}")


def checkpoints(root):
    """Check each file under the supplied root, not external config or linked trees."""
    rows = []
    if root.is_symlink() or root.is_junction():
        raise ValueError("linked root")
    def fail_walk(error):
        raise error

    for directory, subdirs, files in root.walk(on_error=fail_walk):
        subdirs[:] = sorted(name for name in subdirs
                            if not (directory / name).is_junction() and not (directory / name).is_symlink())
        for name in files:
            file = directory / name
            if file.suffix.lower() in EXTENSIONS and not file.is_symlink() and file.is_file():
                rows.append({"file": file.relative_to(root).as_posix(), "bytes": file.stat().st_size})
    return sorted(rows, key=lambda row: row["file"].casefold())


def sanitize(rows):
    """Do not emit names, reference IDs/URLs, content, or arbitrary evidence text."""
    if not isinstance(rows, list):
        raise ValueError("expected list")
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", *EVIDENCE}:
            raise ValueError("unexpected fields")
        handle = row["id"]
        if not isinstance(handle, str) or not HANDLE.fullmatch(handle) or handle in seen:
            raise ValueError("invalid or duplicate handle")
        if any(not isinstance(row[k], str) or row[k] not in values for k, values in EVIDENCE.items()):
            raise ValueError("invalid evidence value")
        seen.add(handle)
    return sorted(rows, key=lambda row: row["id"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoints", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, help="optional local, neutral evidence metadata")
    args = parser.parse_args()
    try:
        assets = sanitize(json.loads(args.ledger.read_text(encoding="utf-8"))) if args.ledger else []
        weights = checkpoints(args.checkpoints)
    except (OSError, ValueError):
        parser.exit(2, "Inventory failed: check the local directory or neutral ledger schema.\n")
    print(json.dumps({"checkpoint_files_on_disk": weights, "asset_evidence": assets}, indent=2))


if __name__ == "__main__":
    main()
