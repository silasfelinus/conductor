#!/usr/bin/env python3
"""Export kept Bespoke Abode renders into kind_robots as game-ready webp files.

WHY THIS EXISTS. Bespoke Abode's isometric items are painted on a flat grey background
(projects/bespoke-abode/ASSET-PIPELINE.md section 2). The game needs them cut out, trimmed
to their alpha bounds and capped at 512 px, and needs room-shell textures as square 512 px
tiles. The first pilot round was processed by hand on 2026-11-29; this script makes every
later round reproducible from its ledger.

A subject is exported when it names both ``keep_lane`` (the lane whose render won) and
``asset`` (``items/<key>`` or ``surfaces/<key>``), and that lane's cell has an ArtImage id.
Items go through background removal (rembg ``isnet-general-use``; install with
``pip install "rembg[cpu]"``) and are written to
``<kind_robots>/public/bespoke-abode/<asset>.webp``. Surfaces are only resized.
Existing files are kept unless ``--force``.

Usage:
    python scripts/export_bespoke_abode_art.py projects/bespoke-abode/art/*.yaml \\
        --kind-robots ../kind_robots
    python scripts/export_bespoke_abode_art.py LEDGER --dry-run

Environment: KR_API_TOKEN, KR_BASE_URL (default https://kindrobots.org).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml
from PIL import Image

PUBLIC_DIR = Path("public/bespoke-abode")
ITEM_EDGE = 512
SURFACE_EDGE = 512
ALPHA_FLOOR = 12


def export_jobs(subjects, kind_robots: Path, force: bool = False):
    """(subject key, ArtImage id, kind, target path) for every exportable subject."""
    jobs = []
    for subject in subjects or []:
        lane = subject.get("keep_lane")
        asset = subject.get("asset")
        if not lane or not asset:
            continue
        cell = (subject.get("art") or {}).get(lane) or {}
        image_id = cell.get("art_image_id")
        if not image_id:
            continue
        kind = asset.split("/", 1)[0]
        if kind not in ("items", "surfaces"):
            raise ValueError(f"{subject.get('key')}: asset must start items/ or surfaces/")
        target = kind_robots / PUBLIC_DIR / f"{asset}.webp"
        if target.exists() and not force:
            continue
        jobs.append((subject["key"], int(image_id), kind, target))
    return jobs


def trim_alpha(image: Image.Image, floor: int = ALPHA_FLOOR) -> Image.Image:
    """Drop faint matting haze below ``floor`` and crop to what remains."""
    rgba = image.convert("RGBA")
    alpha = rgba.getchannel("A").point(lambda value: 0 if value < floor else value)
    rgba.putalpha(alpha)
    box = alpha.getbbox()
    return rgba.crop(box) if box else rgba


def fit(image: Image.Image, edge: int) -> Image.Image:
    copy = image.copy()
    copy.thumbnail((edge, edge), Image.LANCZOS)
    return copy


def cut_out(image: Image.Image, session) -> Image.Image:
    from rembg import remove

    return remove(image.convert("RGB"), session=session, post_process_mask=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ledgers", nargs="+", type=Path)
    parser.add_argument("--kind-robots", type=Path, default=Path("../kind_robots"))
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    jobs = []
    for ledger in args.ledgers:
        data = yaml.safe_load(ledger.read_text()) or {}
        jobs.extend(export_jobs(data.get("subjects"), args.kind_robots, args.force))
    for key, image_id, kind, target in jobs:
        print(f"{key}: ArtImage {image_id} -> {target}")
    if args.dry_run or not jobs:
        return 0

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from export_shifting_lands_cards import load_image

    session = None
    if any(kind == "items" for _, _, kind, _ in jobs):
        from rembg import new_session

        session = new_session("isnet-general-use")
    for key, image_id, kind, target in jobs:
        image = load_image(image_id)
        if kind == "items":
            out = fit(trim_alpha(cut_out(image, session)), ITEM_EDGE)
            quality = 86
        else:
            out = image.convert("RGB").resize((SURFACE_EDGE, SURFACE_EDGE), Image.LANCZOS)
            quality = 84
        target.parent.mkdir(parents=True, exist_ok=True)
        out.save(target, "WEBP", quality=quality, method=6)
        print(f"wrote {target} {out.size}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
