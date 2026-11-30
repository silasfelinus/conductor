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

``--manifest`` also rewrites ``<kind_robots>/utils/bespokeAbode/catalogManifest.ts`` from every
subject whose ``abode`` metadata names it and whose file has shipped, so the game lists exactly the
pieces and textures it can draw. Pilot subjects without ``abode`` metadata stay hand-listed in
``catalog.ts``.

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
ICON_EDGE = 256
ALPHA_FLOOR = 12


def skipped(subject) -> bool:
    """A reviewed render that should not ship: ``abode.skip`` holds the reason."""
    return bool((subject.get("abode") or {}).get("skip"))


def export_jobs(subjects, kind_robots: Path, force: bool = False):
    """(subject key, ArtImage id, kind, target path) for every exportable subject."""
    jobs = []
    for subject in subjects or []:
        lane = subject.get("keep_lane")
        asset = subject.get("asset")
        if not lane or not asset or skipped(subject):
            continue
        cell = (subject.get("art") or {}).get(lane) or {}
        image_id = cell.get("art_image_id")
        if not image_id:
            continue
        kind = asset.split("/", 1)[0]
        if kind not in ("items", "surfaces", "icons"):
            raise ValueError(f"{subject.get('key')}: asset must start items/, surfaces/ or icons/")
        target = kind_robots / PUBLIC_DIR / f"{asset}.webp"
        if target.exists() and not force:
            continue
        jobs.append((subject["key"], int(image_id), kind, target))
    return jobs


SPECK_FRACTION = 0.03


def _label_islands(solid):
    """4-connected component labels for a boolean array (numpy only, no scipy).

    Each solid pixel starts labelled with its own flat index; labels then take the minimum
    over their solid neighbours, with pointer jumping, until nothing changes. Background is -1.
    """
    import numpy as np

    height, width = solid.shape
    big = height * width
    labels = np.where(solid, np.arange(big).reshape(height, width), big)
    while True:
        current = labels.copy()
        current[1:, :] = np.minimum(current[1:, :], labels[:-1, :])
        current[:-1, :] = np.minimum(current[:-1, :], labels[1:, :])
        current[:, 1:] = np.minimum(current[:, 1:], labels[:, :-1])
        current[:, :-1] = np.minimum(current[:, :-1], labels[:, 1:])
        current = np.where(solid, current, big)
        flat = current.ravel()
        inside = flat < big
        while True:
            jumped = flat.copy()
            jumped[inside] = flat[flat[inside]]
            if np.array_equal(jumped, flat):
                break
            flat = jumped
        current = flat.reshape(height, width)
        if np.array_equal(current, labels):
            return np.where(solid, labels, -1)
        labels = current


def _grow(mask, radius: int):
    """Boolean dilation by a square of the given radius (numpy only)."""
    import numpy as np

    out = mask.copy()
    padded = np.pad(mask, radius)
    height, width = mask.shape
    for dy in range(2 * radius + 1):
        for dx in range(2 * radius + 1):
            out |= padded[dy : dy + height, dx : dx + width]
    return out


def drop_specks(alpha: Image.Image, fraction: float = SPECK_FRACTION) -> Image.Image:
    """Clear detached alpha islands smaller than ``fraction`` of the largest one.

    Background removal sometimes keeps a stray curl or shadow fleck beside the piece; it
    would widen the sprite's bounds and float beside it in the room. Islands of a real
    multi-part piece (a bottle cluster) are each well above the threshold and stay.
    """
    import numpy as np

    values = np.asarray(alpha)
    solid = values > 40
    labels = _label_islands(solid)
    ids, sizes = np.unique(labels[solid], return_counts=True)
    if len(ids) < 2:
        return alpha
    kept_ids = ids[sizes >= fraction * sizes.max()]
    kept = np.isin(labels, kept_ids) & solid
    # Faint fringe pixels (alpha <= 40) belong to whichever island they touch.
    fringe = ~solid & _grow(kept, 2)
    out = np.where(kept | fringe, values, 0)
    return Image.fromarray(out.astype(np.uint8), "L")


def trim_alpha(
    image: Image.Image, floor: int = ALPHA_FLOOR, speck_fraction: float = SPECK_FRACTION
) -> Image.Image:
    """Drop faint matting haze below ``floor`` and detached specks, then crop."""
    rgba = image.convert("RGBA")
    alpha = rgba.getchannel("A").point(lambda value: 0 if value < floor else value)
    alpha = drop_specks(alpha, speck_fraction)
    rgba.putalpha(alpha)
    box = alpha.getbbox()
    return rgba.crop(box) if box else rgba


def fit(image: Image.Image, edge: int) -> Image.Image:
    copy = image.copy()
    copy.thumbnail((edge, edge), Image.LANCZOS)
    return copy


def _hsv(colours):
    import numpy as np

    r, g, b = colours[:, 0] / 255, colours[:, 1] / 255, colours[:, 2] / 255
    high = np.maximum(np.maximum(r, g), b)
    low = np.minimum(np.minimum(r, g), b)
    span = high - low
    hue = np.zeros_like(high)
    some = span > 1e-6
    red = some & (high == r)
    green = some & (high == g) & ~red
    blue = some & ~red & ~green
    hue[red] = ((g - b)[red] / span[red]) % 6
    hue[green] = (b - r)[green] / span[green] + 2
    hue[blue] = (r - g)[blue] / span[blue] + 4
    saturation = np.where(high > 1e-6, span / np.maximum(high, 1e-6), 0)
    return hue * 60, saturation, high


def _hue_family(hue, saturation, value, pool, neutral=0.16, window=22, dark=0.1):
    import numpy as np

    candidates = np.where(pool & (value > dark))[0]
    if len(candidates) < 20:
        return None
    is_neutral = saturation[candidates] < neutral
    if is_neutral.mean() >= 0.5:
        return pool & (value > dark) & (saturation < neutral + 0.06)
    coloured = candidates[~is_neutral]
    histogram, _ = np.histogram(hue[coloured], bins=36, range=(0, 360))
    smooth = histogram + np.roll(histogram, 1) + np.roll(histogram, -1)
    peak = (np.argmax(smooth) + 0.5) * 10
    distance = np.abs(((hue - peak + 180) % 360) - 180)
    return pool & (value > dark) & (saturation >= neutral - 0.04) & (distance <= window)


def dye_mask(image: Image.Image) -> Image.Image:
    """Three dye channels for a cut-out item: R main, G trim, B accent.

    Pixels are grouped by hue family, not brightness, so a fabric's light and shadow stay one
    channel. The dominant family is the main channel: when most of the piece is near-neutral
    (linen, steel, white) that is every low-saturation pixel, otherwise every pixel within a
    hue window of the most common hue. The next two families among the rest become trim and
    accent. Near-black outlines and anything left over keep their painted colour.
    """
    import numpy as np

    rgba = np.asarray(image.convert("RGBA"), dtype=np.float32)
    solid = rgba[..., 3] > 40
    out = np.zeros(rgba.shape[:2] + (4,), dtype=np.uint8)
    colours = rgba[..., :3][solid]
    if len(colours) < 30:
        return Image.fromarray(out, "RGBA")
    hue, saturation, value = _hsv(colours)
    pool = np.ones(len(colours), dtype=bool)
    planes = np.zeros((len(colours), 3), dtype=np.uint8)
    for slot in range(3):
        chosen = _hue_family(hue, saturation, value, pool)
        if chosen is None or chosen.sum() < max(30, 0.03 * len(colours)):
            break
        planes[chosen, slot] = 255
        pool &= ~chosen
    out[..., :3][solid] = planes
    out[..., 3] = np.where(solid, 255, 0).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def make_seamless(image: Image.Image, edge: int = SURFACE_EDGE) -> Image.Image:
    """A wall or floor texture that tiles without visible bands or seams.

    Generated textures often carry baked lighting (a vignette, a gradient) and edges that do
    not meet. First the low-frequency light is divided out against a heavy blur, keeping the
    texture's own detail and average colour. Then the edges are cross-faded with a copy rolled
    by half a tile, whose borders come from the middle of the image and so wrap onto each other.
    """
    import numpy as np
    from PIL import ImageFilter

    square = image.convert("RGB").resize((edge, edge), Image.LANCZOS)
    pixels = np.asarray(square, dtype=np.float32)
    light = np.asarray(
        square.filter(ImageFilter.GaussianBlur(radius=edge / 6)), dtype=np.float32
    )
    flat = pixels * (light.mean(axis=(0, 1)) / np.maximum(light, 1.0))
    rolled = np.roll(flat, (edge // 2, edge // 2), axis=(0, 1))
    ramp = np.abs(np.linspace(-1.0, 1.0, edge, dtype=np.float32))
    weight = np.clip((np.maximum.outer(ramp, ramp) - 0.55) / 0.45, 0.0, 1.0)[..., None]
    blended = flat * (1 - weight) + rolled * weight
    return Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8), "RGB")


def mask_target(target: Path) -> Path:
    return target.with_name(target.stem + ".mask.webp")


def cut_out(image: Image.Image, session) -> Image.Image:
    from rembg import remove

    return remove(image.convert("RGB"), session=session, post_process_mask=True)


MANIFEST_PATH = Path("utils/bespokeAbode/catalogManifest.ts")
FIT_BY_MOUNT = {"floor": 0.92, "surface": 0.42, "wall": 1, "rug": 1}


def ts_string(value) -> str:
    return "'" + str(value).replace("\\", "\\\\").replace("'", "\\'") + "'"


def manifest_rows(subjects, kind_robots: Path):
    """(items, surfaces) for subjects with abode metadata whose webp has shipped."""
    items, surfaces, backs = [], [], {}
    for subject in subjects or []:
        meta = subject.get("abode") or {}
        asset = subject.get("asset")
        lane = subject.get("keep_lane")
        front = meta.get("back_of")
        if not front or not asset or not lane or skipped(subject):
            continue
        if not ((subject.get("art") or {}).get(lane) or {}).get("art_image_id"):
            continue
        if (kind_robots / PUBLIC_DIR / f"{asset}.webp").exists():
            mask = kind_robots / PUBLIC_DIR / f"{asset}.mask.webp"
            backs[front] = (
                f"/bespoke-abode/{asset}.webp",
                f"/bespoke-abode/{asset}.mask.webp" if mask.exists() else None,
            )
    for subject in subjects or []:
        meta = subject.get("abode")
        asset = subject.get("asset")
        lane = subject.get("keep_lane")
        if not meta or not asset or not lane or meta.get("back_of") or skipped(subject):
            continue
        image_id = ((subject.get("art") or {}).get(lane) or {}).get("art_image_id")
        if not image_id:
            continue
        if not (kind_robots / PUBLIC_DIR / f"{asset}.webp").exists():
            continue
        src = f"/bespoke-abode/{asset}.webp"
        mask_file = kind_robots / PUBLIC_DIR / f"{asset}.mask.webp"
        if asset.startswith("surfaces/"):
            surfaces.append(
                {
                    "key": asset.split("/", 1)[1],
                    "title": meta.get("title", asset),
                    "src": src,
                    "artImageId": int(image_id),
                    "theme": meta.get("theme"),
                    "part": meta.get("part"),
                }
            )
            continue
        mount = meta.get("mount", "floor")
        footprint = meta.get("footprint") or [1, 1]
        items.append(
            {
                "key": subject["key"],
                "title": meta.get("title", subject["key"]),
                "theme": meta["theme"],
                "category": meta.get("category", "decor"),
                "mount": mount,
                "src": src,
                "artImageId": int(image_id),
                "footprint": [int(footprint[0]), int(footprint[1])],
                "fit": FIT_BY_MOUNT.get(mount, 0.92),
                "symmetric": bool(meta.get("symmetric", False)),
                "glows": bool(meta.get("glows", False)),
                "surface": float(meta.get("surface") or 0),
                "mask": f"/bespoke-abode/{asset}.mask.webp" if mask_file.exists() else None,
                "back": backs.get(subject["key"], (None, None))[0],
                "backMask": backs.get(subject["key"], (None, None))[1],
                "reward": meta.get("reward"),
            }
        )
    return items, surfaces


def render_manifest(items, surfaces) -> str:
    def item_line(row):
        return (
            "  {\n"
            f"    key: {ts_string(row['key'])},\n"
            f"    title: {ts_string(row['title'])},\n"
            f"    theme: {ts_string(row['theme'])},\n"
            f"    category: {ts_string(row['category'])},\n"
            f"    mount: {ts_string(row['mount'])},\n"
            f"    src: {ts_string(row['src'])},\n"
            f"    artImageId: {row['artImageId']},\n"
            f"    footprint: [{row['footprint'][0]}, {row['footprint'][1]}],\n"
            f"    fit: {row['fit']},\n"
            f"    symmetric: {'true' if row['symmetric'] else 'false'},\n"
            f"    glows: {'true' if row['glows'] else 'false'},\n"
            f"    surface: {row['surface']},\n"
            + (f"    mask: {ts_string(row['mask'])},\n" if row.get("mask") else "")
            + (f"    back: {ts_string(row['back'])},\n" if row.get("back") else "")
            + (f"    backMask: {ts_string(row['backMask'])},\n" if row.get("backMask") else "")
            + (f"    reward: {ts_string(row['reward'])},\n" if row.get("reward") else "")
            + "  },\n"
        )

    def surface_line(row):
        extra = ""
        if row.get("theme"):
            extra += f"    theme: {ts_string(row['theme'])},\n"
        if row.get("part"):
            extra += f"    part: {ts_string(row['part'])},\n"
        return (
            "  {\n"
            f"    key: {ts_string(row['key'])},\n"
            f"    title: {ts_string(row['title'])},\n"
            f"    src: {ts_string(row['src'])},\n"
            f"    artImageId: {row['artImageId']},\n"
            f"{extra}"
            "  },\n"
        )

    header = (
        "// Generated by conductor scripts/export_bespoke_abode_art.py from the\n"
        "// projects/bespoke-abode/art ledgers. Lists every exported catalog render that\n"
        "// has shipped under public/bespoke-abode. Edit the ledgers, not this file.\n\n"
        "import type { AbodeItem, AbodeSurface } from './catalog'\n\n"
    )
    items_block = (
        "export const CATALOG_MANIFEST_ITEMS: AbodeItem[] = [\n"
        + "".join(item_line(row) for row in items)
        + "]\n"
        if items
        else "export const CATALOG_MANIFEST_ITEMS: AbodeItem[] = []\n"
    )
    surfaces_block = (
        "export const CATALOG_MANIFEST_SURFACES: AbodeSurface[] = [\n"
        + "".join(surface_line(row) for row in surfaces)
        + "]\n"
        if surfaces
        else "export const CATALOG_MANIFEST_SURFACES: AbodeSurface[] = []\n"
    )
    return header + items_block + "\n" + surfaces_block


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ledgers", nargs="+", type=Path)
    parser.add_argument("--kind-robots", type=Path, default=Path("../kind_robots"))
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--manifest", action="store_true")
    parser.add_argument(
        "--masks-only",
        action="store_true",
        help="rebuild dye masks for items already shipped, without downloading",
    )
    args = parser.parse_args(argv)

    jobs = []
    all_subjects = []
    for ledger in args.ledgers:
        data = yaml.safe_load(ledger.read_text()) or {}
        all_subjects.extend(data.get("subjects") or [])
        jobs.extend(export_jobs(data.get("subjects"), args.kind_robots, args.force))
    if args.masks_only:
        for subject in all_subjects:
            asset = subject.get("asset") or ""
            target = args.kind_robots / PUBLIC_DIR / f"{asset}.webp"
            if asset.startswith("items/") and target.exists():
                dye_mask(Image.open(target)).save(mask_target(target), "WEBP", lossless=True)
                print(f"mask {mask_target(target)}")
        write_manifest(args, all_subjects)
        return 0
    for key, image_id, kind, target in jobs:
        print(f"{key}: ArtImage {image_id} -> {target}")
    if args.dry_run:
        return 0
    if not jobs:
        write_manifest(args, all_subjects)
        return 0

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from export_shifting_lands_cards import load_image

    session = None
    if any(kind in ("items", "icons") for _, _, kind, _ in jobs):
        from rembg import new_session

        session = new_session("isnet-general-use")
    specks = {
        subject.get("key"): float(
            (subject.get("abode") or {}).get("speck_fraction") or SPECK_FRACTION
        )
        for subject in all_subjects
    }
    for key, image_id, kind, target in jobs:
        image = load_image(image_id)
        if kind == "items":
            cut = cut_out(image, session)
            out = fit(trim_alpha(cut, speck_fraction=specks.get(key, SPECK_FRACTION)), ITEM_EDGE)
            quality = 86
            target.parent.mkdir(parents=True, exist_ok=True)
            dye_mask(out).save(mask_target(target), "WEBP", lossless=True)
        elif kind == "icons":
            out = fit(trim_alpha(cut_out(image, session)), ICON_EDGE)
            quality = 88
        else:
            out = make_seamless(image)
            quality = 84
        target.parent.mkdir(parents=True, exist_ok=True)
        out.save(target, "WEBP", quality=quality, method=6)
        print(f"wrote {target} {out.size}")
    write_manifest(args, all_subjects)
    return 0


def write_manifest(args, subjects) -> None:
    if not args.manifest:
        return
    items, surfaces = manifest_rows(subjects, args.kind_robots)
    path = args.kind_robots / MANIFEST_PATH
    path.write_text(render_manifest(items, surfaces))
    print(f"manifest: {len(items)} pieces, {len(surfaces)} textures -> {path}")


if __name__ == "__main__":
    sys.exit(main())
