#!/usr/bin/env python3
"""Render existing Attract Mode coin-drop bumpers using the procedural renderer.

Never send a spoken script, a failed or already rendered entry, or a forced
render. Use the existing admin API, not a new rendering engine.
"""
import json
import os
import sys
from datetime import datetime, timezone

from queue_kind_radio_music import CATALOG_END, api_client, inventory

TARGET = 35
MAX_BUMPERS = TARGET


def eligible(row):
    return (
        row.get("isActive") is True
        and row["station"] == "attract-mode"
        and row["kind"] == "segment"
        and row["audioStatus"] == "NONE"
        and row.get("audioJobId") is None
        and row.get("audioArtImageId") is None
        and isinstance(row.get("slug"), str)
        and row["slug"].startswith("kind-radio-attract-coin-")
        and row.get("doc") == {"script": [{"sfx": "coin-drop"}]}
    )


def render_batch(request, report=print):
    entries = inventory(request)
    bumpers = [
        row for row in entries
        if row.get("isActive") is True
        and row["station"] == "attract-mode"
        and row["kind"] == "segment"
        and isinstance(row.get("slug"), str)
        and row["slug"].startswith("kind-radio-attract-coin-")
    ]
    covered = sum(row["audioStatus"] in {"DONE", "PENDING", "RUNNING"} for row in bumpers)
    candidates = sorted(
        (row for row in bumpers if eligible(row)),
        key=lambda row: (row.get("sortOrder", 0), row["id"]),
    )[:max(0, min(MAX_BUMPERS, TARGET - covered))]
    report(json.dumps({"bumperTarget": TARGET, "covered": covered,
                       "candidateIds": [row["id"] for row in candidates]}))
    receipts = []
    for row in candidates:
        fresh = inventory(request)
        current = next((entry for entry in fresh if entry["id"] == row["id"]), None)
        if not current or not eligible(current):
            report(json.dumps({"entryId": row["id"], "skipped": "state changed"}))
            continue
        result = request("POST", f"/api/slime-radio/{row['id']}/render")
        entry = result.get("entry") if isinstance(result, dict) else None
        duration = result.get("durationSec") if isinstance(result, dict) else None
        if (
            not isinstance(entry, dict)
            or entry.get("id") != row["id"]
            or entry.get("audioStatus") != "DONE"
            or type(duration) not in (int, float)
            or not 0 < duration <= 10
        ):
            raise RuntimeError("No confirmed procedural audio receipt; stopping without retry")
        receipt = {"entryId": row["id"], "durationSec": duration,
                   "status": "DONE", "kind": "procedural-bumper"}
        receipts.append(receipt)
        report(json.dumps(receipt))
    report(json.dumps({"confirmedBumpers": len(receipts)}))
    return receipts


def main():
    if datetime.now(timezone.utc).date() >= CATALOG_END:
        print("Finite catalog drain window ended; no bumper renders attempted")
        return 0
    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN unavailable; no bumper renders attempted", file=sys.stderr)
        return 1
    try:
        render_batch(api_client(token))
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
