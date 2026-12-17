#!/usr/bin/env python3
"""Contact sheets of finished CHARACTER-DOSSIERS repaints (rounds 1 and 2), for keep/redo review.

Silas chose "Repaint all 201" (2026-12-13). A DONE receipt is not a visual
approval, so every repaint is looked at before kind_robots wires it into
utils/slimeCity/artManifest.ts. This script only downloads finished renders
and lays them out with their subject key and ArtImage id; it approves nothing
and writes nothing to either repo.

Renders already listed in DOSSIER-ART-CURATION.json (keep or redo) are
skipped by asset and ArtImage id, so each sweep's sheets show only renders
nobody has judged yet. Round 2 re-renders assets that round 1 judged redo,
so a new image for the same asset still shows up.

Usage:
    KR_API_TOKEN=... python projects/slime-city/art/build_dossier_review_sheets.py --out /tmp/dossier-review
    python projects/slime-city/art/build_dossier_review_sheets.py --dry-run
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ART = Path(__file__).resolve().parent
ROOT = ART.parents[2]
LEDGERS = (
    ART / "CHARACTER-DOSSIERS-ROUND-1.yaml",
    ART / "CHARACTER-DOSSIERS-ROUND-2.yaml",
)
CURATION = ART / "DOSSIER-ART-CURATION.json"
COLS, ROWS = 5, 3
THUMB = (288, 421)  # 832x1216 portrait, scaled
LABEL = 34


def _subjects(ledgers):
    if isinstance(ledgers, Path):
        ledgers = [ledgers]
    for ledger in ledgers:
        if not ledger.is_file():
            continue
        data = yaml.safe_load(ledger.read_text(encoding="utf-8")) or {}
        yield from data.get("subjects") or []


def finished_cells(ledgers=LEDGERS) -> list[dict]:
    """One row per subject whose own lane is DONE with an ArtImage id."""
    rows = []
    for subject in _subjects(ledgers):
        if not isinstance(subject, dict):
            continue
        art = (subject.get("art") or {}).get(subject.get("lane")) or {}
        image_id = art.get("art_image_id")
        if art.get("status") == "DONE" and type(image_id) is int and image_id > 0:
            rows.append(
                {
                    "key": subject["key"],
                    "asset": subject["asset"],
                    "title": subject.get("title", ""),
                    "image_id": image_id,
                    "current_image_id": subject.get("current_image_id"),
                }
            )
    return rows


def reviewed(curation: Path = CURATION) -> set[tuple[str, int]]:
    if not curation.is_file():
        return set()
    data = json.loads(curation.read_text(encoding="utf-8"))
    return {(entry["asset"], entry["imageId"]) for entry in data.get("entries") or []}


def pending_review(ledgers=LEDGERS, curation: Path = CURATION) -> list[dict]:
    done = reviewed(curation)
    return [
        row
        for row in finished_cells(ledgers)
        if (row["asset"], row["image_id"]) not in done
    ]


def load(image_id: int):
    sys.path.insert(0, str(ROOT / "scripts"))
    import enqueue_art_requests as enq  # noqa: E402

    return enq._decode_data_url(enq.fetch_source_image(image_id))


def build_sheets(rows: list[dict], out: Path) -> list[Path]:
    from PIL import Image, ImageDraw

    out.mkdir(parents=True, exist_ok=True)
    per = COLS * ROWS

    def fetch(row):
        try:
            image = load(row["image_id"]).convert("RGB")
            row["size"] = list(image.size)
            image.thumbnail(THUMB)
            return image
        except Exception as error:  # noqa: BLE001 - recorded, sheet still built
            row["error"] = str(error)[:200]
            return None

    with ThreadPoolExecutor(max_workers=6) as pool:
        images = list(pool.map(fetch, rows))
    sheets = []
    for start in range(0, len(rows), per):
        chunk = list(zip(rows[start : start + per], images[start : start + per]))
        sheet = Image.new("RGB", (COLS * THUMB[0], ROWS * (THUMB[1] + LABEL)), "#111")
        draw = ImageDraw.Draw(sheet)
        for index, (row, image) in enumerate(chunk):
            x = (index % COLS) * THUMB[0]
            y = (index // COLS) * (THUMB[1] + LABEL)
            if image is not None:
                sheet.paste(image, (x + (THUMB[0] - image.width) // 2, y))
            else:
                draw.text((x + 6, y + 20), "MISSING", fill="#f55")
            name = row["asset"].split("/")[-1]
            draw.text((x + 4, y + THUMB[1] + 3), name[:44], fill="#fff")
            draw.text((x + 4, y + THUMB[1] + 18), str(row["image_id"]), fill="#bbb")
        path = out / f"dossier-sheet-{start // per + 1:03d}.jpg"
        sheet.save(path, quality=82)
        sheets.append(path)
    (out / "dossier-review-manifest.json").write_text(
        json.dumps({"ledgers": [ledger.name for ledger in LEDGERS], "renders": rows}, indent=2) + "\n",
        encoding="utf-8",
    )
    return sheets


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="folder for sheets and manifest")
    parser.add_argument("--dry-run", action="store_true", help="list renders only")
    args = parser.parse_args(argv)
    rows = pending_review()
    print(f"{len(rows)} finished dossier repaints await review")
    if args.dry_run or not args.out:
        for row in rows:
            print(f"{row['image_id']}\t{row['asset']}")
        return 0
    if not rows:
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / "dossier-review-manifest.json").write_text(
            json.dumps({"ledgers": [ledger.name for ledger in LEDGERS], "renders": []}) + "\n"
        )
        return 0
    sheets = build_sheets(rows, args.out)
    missing = sum(1 for row in rows if row.get("error"))
    print(f"{len(sheets)} sheets written to {args.out}; {missing} renders could not be fetched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
