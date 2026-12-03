"""Prepare private, unreviewed motion candidates for Save the Plumber.

Place original WAN WebPs in INPUT as <ArtImage id>.webp.
Run: python scripts/export_plumber_cinematics.py INPUT NEW_OUTPUT
Requires Pillow, ffmpeg with libx264/libvpx-vp9. No network or publication.
Use a new output directory outside the application/public media tree.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import shutil
import tempfile
from pathlib import Path

from PIL import Image, ImageSequence

from export_plumber_map_clips import encode_mp4

FPS = 16
# Pinned DONE sources from GEN2-CLIPS-1.yaml. No arbitrary source selection.
CLIPS = {
    "intro-discovery": (43383, 251358),
    "intro-capture": (43384, 251359),
    "finale-reversal": (43385, 251360),
    "credits-vista": (43386, 251361),
}


def inspect_source(data: bytes) -> tuple[Image.Image, int, int]:
    """Reject wrong formats, stills, and wildly mistimed or oversized loops."""
    with Image.open(io.BytesIO(data)) as image:
        if image.format != "WEBP" or image.size != (832, 480):
            raise ValueError("Expected original 832x480 WAN WebP")
        count = getattr(image, "n_frames", 1)
        if not 40 <= count <= 90:
            raise ValueError("Expected a roughly four-second animated clip")
        duration = 0
        poster = image.convert("RGB")
        for frame in ImageSequence.Iterator(image):
            frame.load()
            delay = frame.info.get("duration")
            if not isinstance(delay, int) or not 50 <= delay <= 75:
                raise ValueError("Expected approximately 16 fps source timing")
            duration += delay
        if not 3000 <= duration <= 5500:
            raise ValueError("Unexpected cinematic duration")
    return poster, count, duration


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def export(input_dir: Path, output_dir: Path, encoder=encode_mp4) -> dict:
    output_dir = output_dir.resolve()
    if output_dir.exists():
        raise FileExistsError("Use a new private output directory")
    if any(part == "public" for part in output_dir.parts):
        raise ValueError("Do not export unreviewed motion into a public tree")

    # Validate every source before any encoding or final output.
    sources = {}
    for name, (job_id, image_id) in CLIPS.items():
        data = (input_dir / f"{image_id}.webp").read_bytes()
        poster, frames, duration = inspect_source(data)
        sources[name] = (job_id, image_id, data, poster, frames, duration)

    output_dir.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"status": "unreviewed", "fps": FPS, "clips": {}}
    with tempfile.TemporaryDirectory(
        prefix=".plumber-cinematics-", dir=output_dir.parent
    ) as temporary:
        root = Path(temporary)
        for name, source in sources.items():
            job_id, image_id, data, poster, frames, duration = source
            poster.save(root / f"{name}.webp", "WEBP", quality=90)
            encoded = encoder(data, root / f"{name}.mp4", fps=FPS)
            if not isinstance(encoded, int) or encoded < 16 or encoded > frames:
                raise ValueError(f"{name}: invalid encoded frame count")
            assets = {}
            for extension in ("mp4", "webm", "webp"):
                filename = f"{name}.{extension}"
                content = (root / filename).read_bytes()
                if not content:
                    raise ValueError(f"{name}: empty {extension} output")
                assets[extension] = {
                    "file": filename,
                    "bytes": len(content),
                    "sha256": digest(content),
                }
            manifest["clips"][name] = {
                "artJobId": job_id,
                "artImageId": image_id,
                "sourceSha256": digest(data),
                "sourceFrames": frames,
                "sourceDurationMs": duration,
                "encodedFrames": encoded,
                "assets": assets,
            }
        (root / "cinematics.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        # Exclusive destination creation prevents clobbering a prior review.
        shutil.copytree(root, output_dir)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = export(args.input, args.output)
    print(f"Unreviewed cinematic candidates: {len(result['clips'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
