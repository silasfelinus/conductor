#!/usr/bin/env python3
"""One-time, owner-approved production of the existing 133 missing radio broadcasts.

Use the existing studio voice-card renderer. Never force, retry failed or
ambiguous paid requests, expand the approved catalog, or print scripts/secrets.
"""
import argparse
import json
import math
import os
import sys

from queue_kind_radio_music import api_client, inventory

# Frozen authored segment totals and already public counts from the Dec 11
# delivery audit. Attract Mode is procedural and handled separately.
TARGETS = {
    "kind-fm": (4, 0),
    "kslm": (9, 9),
    "big-top": (4, 2),
    "the-ledger": (4, 3),
    "dead-air": (4, 2),
    "union-radio": (4, 2),
    "purr-fm": (4, 2),
    "monstrique-decades": (4, 0),
    "monstrique-losers-lounge": (4, 0),
    "monstrique-drive-in": (5, 0),
    "monstrique-con-floor": (6, 0),
    "kdst-dust-devil": (4, 0),
    "bell-town-vs-storm-crows": (8, 0),
    "ronin-hour": (5, 0),
    "swap-meet-salvage": (6, 0),
    "quarter-pocket": (6, 0),
    "clog-radio": (6, 0),
    "prism-barrage": (6, 0),
    "radio-free-couch": (5, 0),
    "light-lag-40": (4, 0),
    "fame-fm": (5, 0),
    "juniper-after-dark": (6, 0),
    "granny-mayhem": (6, 0),
    "empty-room-cabaret": (6, 0),
    "chaos-classic": (7, 0),
    "chaos-960": (5, 0),
    "chaos-constructed": (5, 0),
    "chaos-draft": (6, 0),
    "chaos-adventures": (5, 0),
}
APPROVED = 133


def eligible(row):
    return (
        row.get("isActive") is True
        and row["station"] in TARGETS
        and row["kind"] == "segment"
        and row["audioStatus"] == "NONE"
        and row.get("audioJobId") is None
        and row.get("audioArtImageId") is None
    )


def speech_script(row):
    doc = row.get("doc")
    lines = doc.get("script") if isinstance(doc, dict) else None
    if not isinstance(lines, list) or not 1 <= len(lines) <= 80:
        raise RuntimeError(f"Invalid script for entry {row['id']}")
    speech = []
    for line in lines:
        if not isinstance(line, dict):
            raise RuntimeError(f"Invalid line for entry {row['id']}")
        if "speaker" in line:
            if not isinstance(line["speaker"], str) or not line["speaker"].strip():
                raise RuntimeError(f"Invalid speaker for entry {row['id']}")
            text = line.get("text")
            if not isinstance(text, str) or not text.strip():
                raise RuntimeError(f"Invalid speech for entry {row['id']}")
            speech.append(text)
        elif not isinstance(line.get("sfx"), str) or not line["sfx"]:
            raise RuntimeError(f"Invalid effect for entry {row['id']}")
    if not speech or sum(map(len, speech)) > 6000:
        raise RuntimeError(f"Unexpected speech scope for entry {row['id']}")
    return len(speech), sum(map(len, speech))


def plan(entries):
    candidates = []
    for station, (target, baseline_done) in TARGETS.items():
        rows = [
            row for row in entries
            if row.get("isActive") is True and row["kind"] == "segment"
            and row["station"] == station
        ]
        done = sum(row["audioStatus"] == "DONE" for row in rows)
        if len(rows) != target or done < baseline_done:
            raise RuntimeError(f"Approved catalog changed for {station}; no paid calls")
        fresh = sorted(
            (row for row in rows if eligible(row)),
            key=lambda row: (row.get("sortOrder", 0), row["id"]),
        )
        if len(fresh) > target - baseline_done:
            raise RuntimeError(f"Approved scope exceeded for {station}")
        for row in fresh:
            speech_script(row)
        candidates.extend(fresh)
    if len(candidates) > APPROVED:
        raise RuntimeError("Approved speech count exceeded")
    return candidates


def render(request, apply=False, report=print):
    candidates = plan(inventory(request))
    counts = [speech_script(row) for row in candidates]
    report(json.dumps({
        "approvedMaximum": APPROVED, "missingSpoken": len(candidates),
        "spokenLines": sum(n for n, _ in counts),
        "spokenCharacters": sum(n for _, n in counts),
        "entryIds": [row["id"] for row in candidates], "apply": apply,
    }))
    receipts = []
    if not apply:
        return receipts
    for row in candidates:
        # Existing endpoint marks the row RUNNING before synthesis. Recheck
        # immediately before each call; never retry a failed/ambiguous request.
        fresh = inventory(request)
        current = next((entry for entry in fresh if entry["id"] == row["id"]), None)
        if not current or not eligible(current):
            report(json.dumps({"entryId": row["id"], "skipped": "state changed"}))
            continue
        if current["station"] != row["station"] or current.get("doc") != row.get("doc"):
            raise RuntimeError(f"Script changed for entry {row['id']}; stopping")
        if current["id"] not in {candidate["id"] for candidate in plan(fresh)}:
            raise RuntimeError(f"Entry {row['id']} outside approved scope")
        report(json.dumps({"entryId": row["id"], "station": row["station"], "attempt": "voice"}))
        result = request("POST", f"/api/slime-radio/{row['id']}/render")
        entry = result.get("entry") if isinstance(result, dict) else None
        duration = result.get("durationSec") if isinstance(result, dict) else None
        if (
            not isinstance(entry, dict) or entry.get("id") != row["id"]
            or entry.get("audioStatus") != "DONE"
            or type(duration) not in (int, float)
            or not math.isfinite(duration) or not 0 < duration <= 330
        ):
            raise RuntimeError(f"No confirmed voice receipt for entry {row['id']}; stopping without retry")
        receipt = {"entryId": row["id"], "station": row["station"],
                   "durationSec": duration, "status": "DONE"}
        receipts.append(receipt)
        report(json.dumps(receipt))
    report(json.dumps({"confirmedSpoken": len(receipts),
                       "durationSec": round(sum(r["durationSec"] for r in receipts), 2)}))
    return receipts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN unavailable; no voice calls attempted", file=sys.stderr)
        return 1
    try:
        render(api_client(token, timeout=300), args.apply)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
