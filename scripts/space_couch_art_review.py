#!/usr/bin/env python3
"""Plan the t-048 art delivery from explicit curator decisions, not DONE jobs.

Read-only. Default output includes every candidate and its current decision.
--approved-only emits exact TS map additions and static-ending export inputs
for accepted candidates only. Never modifies either repo or fetches private art.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

from export_round_art import curator_decision, finished

ROOT = Path(__file__).resolve().parents[1] / "projects/game-of-captains"
TARGETS = {
    "consequencePaintings.ts": "consequences/",
    "casinoEpisodePaintings.ts": "episode/casino-",
    "onboardingArt.ts": "couchscope/wild-end/",
    "artManifest.ts": "endings/",
}


def review_rows(root=ROOT):
    roster = json.loads((root / "art-review-t048.json").read_text())["candidates"]
    if len(roster) != 86:
        raise ValueError("Expected 86 frozen review candidates")
    seen_assets, seen_ids, ledgers = set(), set(), {}
    rows = []
    for item in roster:
        asset, image_id = item["asset"], item["art_image_id"]
        target = item["target"]
        if (
            target not in TARGETS
            or not asset.startswith(TARGETS[target])
            or asset in seen_assets
            or image_id in seen_ids
        ):
            raise ValueError(f"Invalid or duplicate review candidate: {asset}")
        seen_assets.add(asset)
        seen_ids.add(image_id)
        ledger = item["ledger"]
        if ledger not in ledgers:
            if Path(ledger).name != ledger:
                raise ValueError("Expected a ledger basename")
            ledgers[ledger] = yaml.safe_load((root / "art" / ledger).read_text())
        subjects = [
            subject for subject in ledgers[ledger]["subjects"]
            if subject["key"] == item["key"]
        ]
        if len(subjects) != 1:
            raise ValueError(f"Missing or ambiguous subject: {item['key']}")
        subject = subjects[0]
        if subject.get("asset") != "game-of-captains/" + asset:
            raise ValueError(f"Asset mismatch: {asset}")
        decision = curator_decision(subject)
        # A replacement render must be explicitly reconciled in the roster.
        if finished(subject) != image_id and decision != "reject":
            state = "render-changed"
        elif decision == "reject":
            state = "reject"
        elif decision == "keep":
            state = "keep"
        else:
            state = "curation-needed"
        rows.append({**item, "state": state})
    return rows


def approved_plan(rows):
    maps = {name: {} for name in TARGETS if name != "artManifest.ts"}
    endings = []
    for row in rows:
        if row["state"] != "keep":
            continue
        if row["target"] == "artManifest.ts":
            endings.append({
                "asset": "game-of-captains/" + row["asset"],
                "art_image_id": row["art_image_id"],
                "ledger": row["ledger"],
            })
        else:
            maps[row["target"]][row["asset"]] = row["art_image_id"]
    return {"maps": maps, "static_endings": endings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approved-only", action="store_true")
    args = parser.parse_args()
    rows = review_rows()
    if args.approved_only:
        result = approved_plan(rows)
    else:
        counts = {}
        for row in rows:
            counts[row["state"]] = counts.get(row["state"], 0) + 1
        result = {"counts": counts, "candidates": rows}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
