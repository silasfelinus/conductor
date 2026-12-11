"""Build a private title performance from two completed WAN pose-to-pose clips.

Use the motion ledger's gen2-title-pip-outbound and gen2-title-pip-return
subjects, each 832x480, 16 fps, approximately two seconds. Input files
are named <ArtImage id>.webp. Output is deliberately unreviewed; inspect
both transitions, the poster and responsive crop before shipping.

Usage: python scripts/export_plumber_title.py MOTION_LEDGER INPUT NEW_OUTPUT
"""

from __future__ import annotations

import argparse
import io
import json
import shutil
import tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageSequence

from export_plumber_cinematics import FPS, digest
from export_plumber_map_clips import encode_mp4

KEYS = ("gen2-title-pip-outbound", "gen2-title-pip-return")
ROUND = "save-the-plumber-gen2-title-motion-1"


def receipts(ledger: dict) -> list[dict]:
    if ledger.get("round") != ROUND or ledger.get("project_slug") != "save-the-plumber":
        raise ValueError("Expected the Plumber title motion ledger")
    selected = []
    for key in KEYS:
        matches = [s for s in ledger.get("subjects", []) if s.get("key") == key]
        if len(matches) != 1:
            raise ValueError(f"Expected one subject for {key}")
        subject = matches[0]
        art = subject.get("art", {}).get("wan-clips", {})
        job = subject.get("jobs", {}).get("wan-clips")
        image = art.get("art_image_id")
        start = subject.get("source_image_id")
        end = subject.get("last_image_id")
        if (
            art.get("status") != "DONE"
            or subject.get("withdrawn", {}).get("wan-clips")
            or any(type(value) is not int or value <= 0 for value in (job, image, start, end))
            or start == end
        ):
            raise ValueError(f"{key}: missing completed pose-to-pose receipt")
        selected.append({
            "key": key, "artJobId": job, "artImageId": image,
            "sourceImageId": start, "lastImageId": end,
        })
    first, second = selected
    if (
        first["sourceImageId"] != second["lastImageId"]
        or first["lastImageId"] != second["sourceImageId"]
        or first["artImageId"] == second["artImageId"]
        or first["artJobId"] == second["artJobId"]
    ):
        raise ValueError("Title motion must return to the original pose with distinct clips")
    return selected


def decode_half(data: bytes) -> tuple[list[Image.Image], int]:
    frames = []
    duration = 0
    with Image.open(io.BytesIO(data)) as source:
        if source.format != "WEBP" or source.size != (832, 480):
            raise ValueError("Expected original 832x480 WAN WebP")
        if not 24 <= getattr(source, "n_frames", 1) <= 44:
            raise ValueError("Expected approximately two seconds of animation")
        for frame in ImageSequence.Iterator(source):
            frame.load()
            delay = frame.info.get("duration")
            if not isinstance(delay, int) or not 50 <= delay <= 75:
                raise ValueError("Expected approximately 16 fps source timing")
            duration += delay
            frames.append(frame.convert("RGB"))
    if not 1500 <= duration <= 2750:
        raise ValueError("Unexpected title half duration")
    return frames, duration


def export(ledger: dict, input_dir: Path, output_dir: Path, encoder=encode_mp4) -> dict:
    output_dir = output_dir.resolve()
    if output_dir.exists():
        raise FileExistsError("Use a new private output directory")
    if "public" in output_dir.parts:
        raise ValueError("Do not export unreviewed motion into a public tree")
    sources = receipts(ledger)
    frames = []
    for receipt in sources:
        data = (input_dir / f"{receipt['artImageId']}.webp").read_bytes()
        half, duration = decode_half(data)
        receipt.update(
            sourceSha256=digest(data), sourceFrames=len(half), sourceDurationMs=duration
        )
        frames.extend(half)
    # Encode the two halves together, not as independently looped clips.
    combined = io.BytesIO()
    frames[0].save(
        combined, format="WEBP", save_all=True, append_images=frames[1:],
        duration=63, lossless=True, loop=0,
    )
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".plumber-title-", dir=output_dir.parent) as temp:
        root = Path(temp)
        frames[0].save(root / "title-performance.webp", "WEBP", quality=90)
        encoded = encoder(combined.getvalue(), root / "title-performance.mp4", fps=FPS)
        if type(encoded) is not int or not 32 <= encoded <= len(frames):
            raise ValueError("Invalid encoded title frame count")
        assets = {}
        for extension in ("mp4", "webm", "webp"):
            filename = f"title-performance.{extension}"
            content = (root / filename).read_bytes()
            if not content:
                raise ValueError(f"Empty title {extension} output")
            assets[extension] = {
                "file": filename, "bytes": len(content), "sha256": digest(content),
            }
        manifest = {
            "status": "unreviewed", "fps": FPS, "sources": sources,
            "sourceJoinFrame": sources[0]["sourceFrames"],
            "encodedFrames": encoded, "assets": assets,
        }
        (root / "title-performance.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        shutil.copytree(root, output_dir)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = export(yaml.safe_load(args.ledger.read_text()), args.input, args.output)
    print(f"Unreviewed title candidate: {result['encodedFrames']} encoded frames")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
