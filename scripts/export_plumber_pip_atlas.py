"""Build a private review atlas from a heroine's reviewed WAN motion clips.

Place the original animated WebPs in INPUT as <ArtImage id>.webp.
Run: python scripts/export_plumber_pip_atlas.py INPUT NEW_OUTPUT [--heroine NAME]
The heroine defaults to Pip; HEROINES lists every pinned roster atlas and the
output is <heroine>-motion.{webp,json}.
No network, credentials, source changes or media-share writes. The output is
a candidate for visual review, not a shipped game asset.

After an actual frame review, rerun with --omit for any rejected clip and
--reviewed "<who/when: note>" to mark the manifest reviewed. Omitted clips
fall back to the game's painted art at runtime.

Some sources are usable only in part. SOURCE_FRAMES pins the reviewed,
zero-based, inclusive source-frame range for those clips. GEN2-PIP-MOTION-2
review, 2026-12-07 PT, tightened in the 2026-12-10 PT atlas frame review: skid
287808 keeps frames 6-16 (frame 5 is an upright pose that pops against the lean)
and hurt 287809 keeps frames 8-16 (the dazed sit-down in 15-16 reads smaller,
but dropping it would fall under the 500 ms animated-source floor). Trims apply to decoded source frames before 16 fps sampling.

Marisol and Tala pins come from the 2026-12-13 PT frame review of
GEN2-MARISOL-MOTION-1 and GEN2-TALA-MOTION-1 (verdicts per cell in those
ledgers). Only KEEP clips are pinned: Marisol hurt 289088 and Tala hurt 289095
keep frames 3-16 (0-2 are unchanged idle) and Tala skid 289094 keeps frames
2-12 (frame 0 off-style, 1 smeared, 13-16 ghosting). Their run and climb clips
are absent until the GEN2-*-MOTION-2 replacements pass review, so the runtime
falls back to painted art for those states.

GEN2-*-MOTION-2 review, 2026-12-13 PT: Marisol climb 289313/289314 KEEP whole
(the raised arm swaps; whole-clip seams 3.8/5.0) and is pinned. Tala run-forward
289315 still doubles its stride (REJECT), so Tala run and climb stay absent.

A trim may also be several ascending, non-overlapping ranges, joined in order.
Ji-woo (2026-12-16 PT review of GEN2-JIWOO-MOTION-1/-2): idle 290098 KEEP whole;
jump 290183 keeps rise frames 0-1 and fall frames 6-16. Frame 2 lifts the fist to
4 px from the top edge (it would set a smaller common scale), frame 3 flat-cuts
the boots on the bottom edge and 4-5 are a legs-straight standing transition, so
the clip snaps from the rise pose to the fall pose at the apex, as the runtime
maps jump progress to vertical velocity.

2026-12-16 21:50Z PT-session review: Ji-woo landing 290249 KEEP whole (a clean
snap from the fall keeper to idle); skid 290250 and hurt 290251 REJECT
(requeued as GEN2-JIWOO-MOTION-4); run halves 290243/290244 stay unpinned (two
strides per half). Odette idle 290252 KEEP whole; her other MOTION-1/-2 clips
are rejected or partial and requeued as GEN2-ODETTE-MOTION-3.

2026-12-17 05:45Z PT-session review of GEN2-JIWOO-MOTION-4 and GEN2-ODETTE-MOTION-3:
Ji-woo hurt 290316 keeps frames 8-16 (0-7 smear the sleeves and head); her
skid retries stay unpinned (290308 shrinks to the smaller 289986 end-pose
scale, 290312 ghosts). Odette jump 290318 KEEP whole and hurt 290324 keeps
frames 4-16 (0-3 are a slow idle lead-in). Odette climb-return 290327 is a KEEP
half but stays unpinned until a forward half passes. WAN leaves a lone
near-white corner pixel in some frames (290316 frames 5-13 at (639, 0)); matte()
now clears isolated border pixels so one speck cannot widen the crop box.

2026-12-17 18:45Z PT-session review of GEN2-HODAN-MOTION-1 and GEN2-PRIYA-MOTION-1:
Hodan idle 290338, jump 290340 and landing 290342 KEEP whole (their seed-a
twins ghost). Priya idle 290347 and landing 290375 KEEP whole; jump 290373
keeps rise frames 0-1 and fall frames 8-16 (2-7 smear the arms and braid).
Both heroines' climb halves stay unpinned: the sharp pairs (Hodan 290344/290346,
Priya 290378/290381) seam at 13-17 mean masked difference against 4-6 for kept
loops, and Hodan's dip through a front guard and a planted stride. Priya hurt
290376/290377 REJECT (smear, turn toward the viewer).

2026-12-19 PT review of GEN2-HEROINE-SKID-1 and RUN-LOOP-1 seed b: Hodan hurt 290443
keeps frames 8-16 (0-7 are unchanged idle). Hodan skid 290434 is sharp from
frame 6 but stays unpinned: its flat dust streak vanishes between frames 10
and 11, which shifts the bbox-centred figure about 45 px of a 160 px cell. Ji-woo skid 290440 keeps frames
8-16, the planted brace with the arm thrown back (6-7 ghost an arm; 9-16 alone
would fall under the 500 ms floor). Priya's
whole-loop run 290433 keeps frames 0-31: frame 32 repeats frame 0 (mean
difference 3.6 against a 15.1 average step), so dropping it closes the loop
without a hitch. Priya and Odette skid clips, Hodan skid seed b and hurt seed a
are rejected (verdicts in the ledger).

2026-12-21 PT review of GEN2-NOVA-MOTION-2: Nova idle 290827 keeps frames 0-31, a
steady whole loop from standing pose 290713 with one blade and one boot throughout
(frame 32 repeats frame 0). Her jump and hurt clips are rejected (verdicts in the
ledger), so every other Nova pose keeps the painted art.

2026-12-23 PT review of GEN2-HEROINE-RUN-LOOP-2, GEN2-HODAN-MOTION-2, GEN2-JIWOO-MOTION-5
and GEN2-NOVA-MOTION-1: whole-loop runs KEEP for Hodan 291123, Odette 291126, Marisol 291128
and Tala 291130 (frames 0-31; frame 32 repeats frame 0). Ji-woo run 291125 repeats a frame
about every fourth step, so its spans drop the repeats (25 frames). Hodan climb 291132 keeps
frames 0-31, and Hodan skid 291134 keeps the planted brace, frames 6-16 (0-3 smear). Ji-woo's
climbs and Nova's runs are rejected (verdicts in the ledgers).

2026-12-23 PT review of GEN2-ODETTE-MOTION-4, GEN2-PRIYA-MOTION-2 and GEN2-TALA-MOTION-3:
Odette landing 291144 keeps frames 0-9 (the touchdown and settle; 10-16 stand still). Priya
hurt 291148 keeps frames 2-10, the yelp and backward flinch (11-16 smear the feet). Tala climb
291150 keeps frames 0-31, two clean alternating pulls. Odette's climb and skids, Priya's climb
and skids and the other seeds are rejected or not pinned (verdicts in the ledgers).
"""

from __future__ import annotations

import argparse
import json
import math
from collections import deque
from pathlib import Path

from PIL import Image, ImageSequence

FPS = 16
CELL = 160
COLS = 12
PIVOT = (80, 152)
PIP_CLIPS = {
    "idle": (279510,),
    "run": (279511, 279512),
    "jump": (279513,),
    "landing": (279514,),
    "climb": (287957, 287958),
    "skid": (287808,),
    "hurt": (287809,),
}
LOOPING = {"idle", "run", "climb"}
# Reviewed inclusive source-frame ranges; sources not listed are used whole.
PIP_SOURCE_FRAMES = {
    287808: (6, 16),
    287809: (8, 16),
}
HEROINES = {
    "pip": {"clips": PIP_CLIPS, "source_frames": PIP_SOURCE_FRAMES},
    "marisol": {
        "clips": {
            "idle": (288830,),
            "jump": (289085,),
            "landing": (289086,),
            "skid": (289087,),
            "hurt": (289088,),
            "climb": (289313, 289314),
            "run": (291128,),
        },
        "source_frames": {289088: (3, 16), 291128: (0, 31)},
    },
    "tala": {
        "clips": {
            "idle": (289089,),
            "jump": (289090,),
            "landing": (289091,),
            "skid": (289094,),
            "hurt": (289095,),
            "run": (291130,),
            "climb": (291150,),
        },
        "source_frames": {289094: (2, 12), 289095: (3, 16), 291130: (0, 31), 291150: (0, 31)},
    },
    "jiwoo": {
        "clips": {
            "idle": (290098,),
            "jump": (290183,),
            "landing": (290249,),
            "skid": (290440,),
            "hurt": (290316,),
            "run": (291125,),
        },
        "source_frames": {
            290183: ((0, 1), (6, 16)),
            290440: (8, 16),
            290316: (8, 16),
            291125: ((0, 2), (4, 6), (8, 11), (13, 15), (17, 19), (21, 24), (26, 28), (30, 31)),
        },
    },
    "odette": {
        "clips": {
            "idle": (290252,),
            "jump": (290318,),
            "hurt": (290324,),
            "run": (291126,),
            "landing": (291144,),
        },
        "source_frames": {290324: (4, 16), 291126: (0, 31), 291144: (0, 9)},
    },
    "hodan": {
        "clips": {
            "idle": (290338,),
            "jump": (290340,),
            "landing": (290342,),
            "hurt": (290443,),
            "run": (291123,),
            "climb": (291132,),
            "skid": (291134,),
        },
        "source_frames": {290443: (8, 16), 291123: (0, 31), 291132: (0, 31), 291134: (6, 16)},
    },
    "priya": {
        "clips": {
            "idle": (290347,),
            "run": (290433,),
            "jump": (290373,),
            "landing": (290375,),
            "hurt": (291148,),
        },
        "source_frames": {290433: (0, 31), 290373: ((0, 1), (8, 16)), 291148: (2, 10)},
    },
    "nova": {
        "clips": {
            "idle": (290827,),
        },
        "source_frames": {290827: (0, 31)},
    },
}
# Pip aliases kept for existing callers and tests.
CLIPS = PIP_CLIPS
SOURCE_FRAMES = PIP_SOURCE_FRAMES


def matte(frame: Image.Image) -> Image.Image:
    """Remove only edge-connected neutral whites; keep enclosed highlights."""
    image = frame.convert("RGBA")
    width, height = image.size
    pixels = image.load()
    pending = deque(
        [(x, 0) for x in range(width)]
        + [(x, height - 1) for x in range(width)]
        + [(0, y) for y in range(height)]
        + [(width - 1, y) for y in range(height)]
    )
    seen = set()
    while pending:
        x, y = pending.popleft()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        r, g, b, a = pixels[x, y]
        if a and (min(r, g, b) < 228 or max(r, g, b) - min(r, g, b) > 24):
            continue
        pixels[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < width and 0 <= ny < height:
                pending.append((nx, ny))
    # A lone border pixel just under the white threshold is render noise, not art.
    border = {(x, 0) for x in range(width)} | {(x, height - 1) for x in range(width)}
    border |= {(0, y) for y in range(height)} | {(width - 1, y) for y in range(height)}
    for x, y in border:
        if not pixels[x, y][3]:
            continue
        neighbours = [
            (nx, ny)
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
            if 0 <= nx < width and 0 <= ny < height
        ]
        if all(not pixels[nx, ny][3] for nx, ny in neighbours):
            pixels[x, y] = (0, 0, 0, 0)
    if image.getchannel("A").getbbox() is None:
        raise ValueError("Frame has no remaining silhouette")
    return image


def frame_spans(frame_range) -> list[tuple[int, int]]:
    """Normalise one (start, end) span or a sequence of spans."""
    if frame_range and isinstance(frame_range[0], int):
        return [tuple(frame_range)]
    return [tuple(span) for span in frame_range]


def sample_clip(path: Path, frame_range=None) -> list[Image.Image]:
    """Sample the source timing at 16 fps; reject still or mistimed sources.

    frame_range keeps only that inclusive, zero-based span of source frames,
    or several ascending, non-overlapping spans joined in order.
    """
    with Image.open(path) as source:
        frames = []
        ends = []
        total = 0
        for frame in ImageSequence.Iterator(source):
            # WebP timing is populated lazily when the frame is decoded.
            frame.load()
            duration = frame.info.get("duration")
            if not isinstance(duration, (int, float)) or duration <= 0:
                raise ValueError(f"{path.name}: missing frame timing")
            frames.append((duration, frame.convert("RGBA")))
    if frame_range is not None:
        kept = []
        previous = -1
        for start, end in frame_spans(frame_range):
            if not previous < start <= end < len(frames):
                raise ValueError(
                    f"{path.name}: frame range {start}-{end} outside "
                    f"{previous + 1}-{len(frames) - 1}"
                )
            kept.extend(frames[start : end + 1])
            previous = end
        frames = kept
    for duration, _ in frames:
        total += duration
        ends.append(total)
    frames = [image for _, image in frames]
    if len(frames) < 8 or total < 500:
        raise ValueError(f"{path.name}: not an adequate animated source")
    count = round(total * FPS / 1000)
    index = 0
    chosen = []
    for i in range(count):
        target = min(total - 1, (i + 0.5) * 1000 / FPS)
        while index < len(ends) - 1 and ends[index] <= target:
            index += 1
        chosen.append(matte(frames[index]))
    return chosen


def pack_frames(frames: list[Image.Image]) -> Image.Image:
    """Use one common scale, a fixed center and a stable bottom/foot pivot."""
    if not frames:
        raise ValueError("No frames to pack")
    crops = [frame.crop(frame.getchannel("A").getbbox()) for frame in frames]
    scale = min(
        (CELL - 16) / max(frame.width for frame in crops),
        (CELL - 16) / max(frame.height for frame in crops),
    )
    atlas = Image.new("RGBA", (COLS * CELL, math.ceil(len(crops) / COLS) * CELL))
    for index, frame in enumerate(crops):
        size = (
            max(1, round(frame.width * scale)),
            max(1, round(frame.height * scale)),
        )
        resized = frame.resize(size, Image.Resampling.LANCZOS)
        x = (index % COLS) * CELL + PIVOT[0] - resized.width // 2
        y = (index // COLS) * CELL + PIVOT[1] - resized.height
        atlas.paste(resized, (x, y))
    return atlas


def trim_record(frame_range) -> list:
    """Manifest form: [start, end] for one span, [[start, end], ...] for several."""
    spans = frame_spans(frame_range)
    return list(spans[0]) if len(spans) == 1 else [list(span) for span in spans]


def export(
    input_dir: Path,
    output_dir: Path,
    omit: tuple[str, ...] = (),
    reviewed: str | None = None,
    heroine: str = "pip",
) -> dict:
    if heroine not in HEROINES:
        raise ValueError(f"Unknown heroine {heroine!r}; pinned: {sorted(HEROINES)}")
    clip_ids = HEROINES[heroine]["clips"]
    source_frames = HEROINES[heroine]["source_frames"]
    if output_dir.exists():
        raise FileExistsError("Use a new output directory; never overwrite a review")
    unknown = set(omit) - set(clip_ids)
    if unknown or set(omit) >= set(clip_ids) or "idle" in omit:
        raise ValueError(f"Cannot omit {sorted(omit)}; idle and one clip are required")
    cells = []
    clips = {}
    for name, ids in clip_ids.items():
        if name in omit:
            continue
        first = len(cells)
        for image_id in ids:
            cells.extend(
                sample_clip(input_dir / f"{image_id}.webp", source_frames.get(image_id))
            )
        clips[name] = {
            "first": first,
            "count": len(cells) - first,
            "fps": FPS,
            "loop": name in LOOPING,
            "sourceImageIds": list(ids),
        }
        trims = {
            str(image_id): trim_record(source_frames[image_id])
            for image_id in ids
            if image_id in source_frames
        }
        if trims:
            clips[name]["sourceFrames"] = trims
    atlas = pack_frames(cells)
    asset = f"{heroine}-motion"
    manifest = {
        "status": "reviewed" if reviewed else "unreviewed",
        "heroine": heroine,
        "asset": f"{asset}.webp",
        "cell": CELL,
        "cols": COLS,
        "rows": atlas.height // CELL,
        "pivot": list(PIVOT),
        "clips": clips,
    }
    if reviewed:
        manifest["review"] = {"note": reviewed, "omitted": sorted(omit)}
    output_dir.mkdir(parents=True, exist_ok=False)
    atlas.save(output_dir / f"{asset}.webp", "WEBP", lossless=True)
    (output_dir / f"{asset}.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--heroine", default="pip", choices=sorted(HEROINES))
    parser.add_argument(
        "--omit",
        action="append",
        default=[],
        choices=sorted({name for h in HEROINES.values() for name in h["clips"]}),
    )
    parser.add_argument(
        "--reviewed", help="Reviewer and note; marks the manifest reviewed"
    )
    args = parser.parse_args()
    result = export(
        args.input, args.output, tuple(args.omit), args.reviewed, args.heroine
    )
    print(
        f"{result['status'].title()} {args.heroine.title()} atlas: "
        f"{result['rows']} atlas rows"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
