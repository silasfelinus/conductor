#!/usr/bin/env python3
"""Inspect private companion motion candidates; never approve or upload them."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageStat
import yaml

MAX_BYTES = 32 * 1024 * 1024
PILOTS = (
    ("SERENDIPITY-MOTION-PILOT-1.yaml", False),
    ("SABRINA-MOTION-PILOT-1.yaml", True),
)


def difference(left: Image.Image, right: Image.Image) -> float:
    return sum(ImageStat.Stat(ImageChops.difference(left, right)).mean) / (3 * 255)


def inspect_webp(data: bytes, size: tuple[int, int], fps: int, seconds: int) -> dict:
    if not data or len(data) > MAX_BYTES:
        raise ValueError("candidate byte budget exceeded")
    with Image.open(io.BytesIO(data), formats=["WEBP"]) as clip:
        expected = fps * seconds
        if clip.size != size or not clip.is_animated:
            raise ValueError("expected an animated WebP at the requested dimensions")
        if abs(clip.n_frames - expected) > 2 or clip.info.get("loop") != 0:
            raise ValueError("unexpected frame count or loop mode")
        duration = 0
        first = previous = None
        max_step = 0.0
        for i in range(clip.n_frames):
            clip.seek(i)
            clip.load()
            delay = clip.info.get("duration", 0)
            if not 0 < delay <= 2 * 1000 / fps:
                raise ValueError("invalid frame duration")
            duration += delay
            frame = clip.convert("RGB")
            if first is None:
                first = frame
            if previous is not None:
                max_step = max(max_step, difference(previous, frame))
            previous = frame
        if abs(duration - seconds * 1000) > 2 * 1000 / fps or not max_step:
            raise ValueError("unexpected duration or static frames")
        return {
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "width": size[0],
            "height": size[1],
            "frames": clip.n_frames,
            "durationMs": duration,
            "maxAdjacentDifference": round(max_step, 6),
            "loopSeamDifference": round(difference(previous, first), 6),
            "visualReviewRequired": True,
        }


def inspect_pack(ledger_dir: Path, candidate_dir: Path) -> list[dict]:
    results = []
    seen = set()
    for name, mature in PILOTS:
        ledger = yaml.safe_load((ledger_dir / name).read_text(encoding="utf-8"))
        if ledger.get("is_public") is not False or ledger.get("is_mature") is not mature:
            raise ValueError("incorrect pilot privacy or maturity")
        lane = ledger["lanes"][0]
        if lane["engine"] != "wan" or lane["output_format"] != "webp":
            raise ValueError("unexpected pilot output format")
        for subject in ledger["subjects"]:
            receipt = subject.get("art", {}).get(lane["key"], {})
            job = subject.get("jobs", {}).get(lane["key"])
            image = receipt.get("art_image_id")
            if (receipt.get("status") != "DONE" or type(job) is not int or job <= 0
                    or type(image) is not int or image <= 0 or image in seen):
                raise ValueError("missing or duplicate completed pilot receipt")
            seen.add(image)
            row = {"key": subject["key"], "artJobId": job, "artImageId": image,
                   "isMature": mature, "isPublic": False, "status": "candidate-missing"}
            path = candidate_dir / f"{image}.webp"
            if path.is_symlink():
                raise ValueError("candidate symlinks are not accepted")
            if path.is_file():
                with path.open("rb") as stream:
                    data = stream.read(MAX_BYTES + 1)
                size = tuple(map(int, subject["size"].split("x")))
                row.update(inspect_webp(data, size, lane["fps"], subject["duration"]))
                row["status"] = "local-candidate-inspected"
            results.append(row)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate_dir", type=Path)
    args = parser.parse_args()
    ledger_dir = Path(__file__).resolve().parents[1] / "projects/serendipity/art"
    try:
        results = inspect_pack(ledger_dir, args.candidate_dir)
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError):
        print(json.dumps({"status": "inspection-failed"}))
        return 1
    print(json.dumps({"candidates": results, "approved": False}, indent=2))
    return 0 if all(row["status"] == "local-candidate-inspected" for row in results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
