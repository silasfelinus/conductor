"""Prepare reviewed Space Couch cast clips (CAST-INTROS-ROUND-1) for shipping.

Only cells whose ledger verdict starts with ``keep`` and whose WAN render is DONE
are exported. Place each original WAN WebP in INPUT as <ArtImage id>.webp.

Run: python scripts/export_couch_cast_clips.py INPUT NEW_OUTPUT [--ledger LEDGER]
Requires Pillow and ffmpeg with libx264/libvpx-vp9. No network or publication.
Glance clips are seamless loops; intros play once and keep their final frame,
which the selection screen holds as the sitcom freeze-frame. Copy the reviewed
output to kind_robots public/game-of-captains/clips/ and paste the printed keys
into utils/gameOfCaptains/castClips.ts COUCH_CAST_CLIPS.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageSequence

from export_plumber_map_clips import encode_mp4

FPS = 16
LEDGER = (
    Path(__file__).resolve().parent.parent
    / "projects/game-of-captains/art/CAST-INTROS-ROUND-1.yaml"
)
ASSET_PREFIX = "game-of-captains/clips/"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def kept(ledger: dict) -> list[tuple[str, int, tuple[int, int], bool]]:
    """(clip key, ArtImage id, size, loop) for every reviewed keep."""
    cells = []
    for subject in ledger["subjects"]:
        if not str(subject.get("verdict") or "").startswith("keep"):
            continue
        art = (subject.get("art") or {}).get("wan-clips") or {}
        if art.get("status") != "DONE" or not art.get("art_image_id"):
            raise ValueError(f"{subject['key']}: kept without a DONE render")
        asset = subject["asset"]
        if not asset.startswith(ASSET_PREFIX):
            raise ValueError(f"{subject['key']}: unexpected asset path")
        width, height = (int(part) for part in subject["size"].split("x"))
        cells.append(
            (
                asset[len(ASSET_PREFIX):],
                int(art["art_image_id"]),
                (width, height),
                bool(subject.get("loop")),
            )
        )
    return cells


def inspect_source(data: bytes, size: tuple[int, int]) -> tuple[int, int]:
    """Reject wrong formats, stills and mistimed clips."""
    with Image.open(io.BytesIO(data)) as image:
        if image.format != "WEBP" or image.size != size:
            raise ValueError(f"Expected an original {size[0]}x{size[1]} WAN WebP")
        count = getattr(image, "n_frames", 1)
        if not 24 <= count <= 64:
            raise ValueError("Expected a two- to four-second clip")
        duration = 0
        for frame in ImageSequence.Iterator(image):
            frame.load()
            delay = frame.info.get("duration")
            if not isinstance(delay, int) or not 50 <= delay <= 75:
                raise ValueError("Expected approximately 16 fps source timing")
            duration += delay
    return count, duration


def encode_once(data: bytes, out_path: Path, fps: int = FPS) -> int:
    """Every frame in order, no crossfade, so the last frame is the freeze."""
    image = Image.open(io.BytesIO(data))
    width, height = (d - d % 2 for d in image.size)
    frames = []
    for index in range(getattr(image, "n_frames", 1)):
        image.seek(index)
        frames.append(image.convert("RGB").crop((0, 0, width, height)))
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}",
        "-r", str(fps), "-i", "-",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "slow",
        "-movflags", "+faststart", "-an", str(out_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for frame in frames:
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed for {out_path}")
    webm = out_path.with_suffix(".webm")
    vp9 = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_path),
           "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "30", "-row-mt", "1",
           "-an", str(webm)]
    if subprocess.run(vp9).returncode != 0:
        raise RuntimeError(f"ffmpeg failed for {webm}")
    return len(frames)


def export(input_dir: Path, output_dir: Path, ledger: dict,
           loop_encoder=encode_mp4, once_encoder=encode_once) -> dict:
    output_dir = output_dir.resolve()
    if output_dir.exists():
        raise FileExistsError("Use a new private output directory")
    if any(part == "public" for part in output_dir.parts):
        raise ValueError("Do not export into a public tree; ship after review")

    cells = kept(ledger)
    sources = {}
    for key, image_id, size, loop in cells:
        data = (input_dir / f"{image_id}.webp").read_bytes()
        frames, duration = inspect_source(data, size)
        sources[key] = (image_id, data, frames, duration, loop)

    output_dir.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"status": "reviewed-keeps", "fps": FPS, "clips": {}}
    with tempfile.TemporaryDirectory(
        prefix=".couch-cast-clips-", dir=output_dir.parent
    ) as temporary:
        root = Path(temporary)
        for key, (image_id, data, frames, duration, loop) in sources.items():
            target = root / f"{key}.mp4"
            target.parent.mkdir(parents=True, exist_ok=True)
            encoder = loop_encoder if loop else once_encoder
            encoded = encoder(data, target, fps=FPS)
            if not isinstance(encoded, int) or encoded < 16 or encoded > frames:
                raise ValueError(f"{key}: invalid encoded frame count")
            assets = {}
            for extension in ("mp4", "webm"):
                content = (root / f"{key}.{extension}").read_bytes()
                if not content:
                    raise ValueError(f"{key}: empty {extension} output")
                assets[extension] = {
                    "file": f"{key}.{extension}",
                    "bytes": len(content),
                    "sha256": digest(content),
                }
            manifest["clips"][key] = {
                "artImageId": image_id,
                "loop": loop,
                "sourceSha256": digest(data),
                "sourceFrames": frames,
                "sourceDurationMs": duration,
                "encodedFrames": encoded,
                "assets": assets,
            }
        (root / "clips.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        shutil.copytree(root, output_dir)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ledger", type=Path, default=LEDGER)
    args = parser.parse_args()
    ledger = yaml.safe_load(args.ledger.read_text(encoding="utf-8"))
    result = export(args.input, args.output, ledger)
    print(f"Exported {len(result['clips'])} reviewed cast clips. COUCH_CAST_CLIPS:")
    for key in sorted(result["clips"]):
        print(f"  '{key}',")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
