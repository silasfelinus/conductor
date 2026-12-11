#!/usr/bin/env python3
"""Seed missing canon via the studio and queue a bounded batch of local ACE-Step songs.

No voice synthesis, forced renders, failed-job retries, or direct DB changes.
A transport error stops the batch rather than retrying a possibly accepted POST.
"""
import argparse
from collections import Counter
from datetime import date, datetime, timezone
import json
import os
import re
import sys
import urllib.error
import urllib.request

ORIGIN = "https://kindrobots.org"
MAX_BATCH = 32
MAX_IN_FLIGHT = 40
# Fixed targets from the completed December 10 catalog inventory. This is a
# finite release drain, not a generator of new songs or a recurring content lane.
CATALOG_TARGETS = {
    "kind-fm": 8,
    "kslm": 8,
    "big-top": 8,
    "the-ledger": 8,
    "dead-air": 8,
    "union-radio": 8,
    "purr-fm": 8,
    "monstrique-decades": 8,
    "monstrique-losers-lounge": 8,
    "monstrique-drive-in": 8,
    "monstrique-con-floor": 8,
    "kdst-dust-devil": 8,
    "bell-town-vs-storm-crows": 8,
    "ronin-hour": 8,
    "swap-meet-salvage": 8,
    "quarter-pocket": 8,
    "attract-mode": 35,
    "clog-radio": 9,
    "prism-barrage": 8,
    "radio-free-couch": 8,
    "light-lag-40": 8,
    "fame-fm": 8,
    "juniper-after-dark": 8,
    "granny-mayhem": 8,
    "empty-room-cabaret": 8,
    "chaos-classic": 8,
    "chaos-960": 8,
    "chaos-constructed": 8,
    "chaos-draft": 8,
    "chaos-adventures": 8,
}
CATALOG_END = date(2026, 12, 24)
IN_FLIGHT = {"PENDING", "RUNNING"}
COVERED = IN_FLIGHT | {"DONE"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def api_client(token):
    opener = urllib.request.build_opener(NoRedirect())

    def request(method, path):
        req = urllib.request.Request(
            ORIGIN + path,
            data=b"{}" if method == "POST" else None,
            headers={
                "Authorization": "Bearer " + token,
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method=method,
        )
        try:
            with opener.open(req, timeout=45) as response:
                result = json.load(response)
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"{method} {path}: HTTP {exc.code}") from None
        except (OSError, ValueError):
            raise RuntimeError(f"{method} {path}: transport/response failure") from None
        if not isinstance(result, dict) or result.get("success") is not True:
            raise RuntimeError(f"{method} {path}: unsuccessful response")
        return result.get("data")

    return request


def inventory(request):
    # The established admin GET seeds only missing canonical slugs, and
    # reconciles existing ArtJobs; it never overwrites approved entries.
    data = request("GET", "/api/slime-radio")
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise RuntimeError("Invalid radio studio inventory")
    entries = data["entries"]
    ids = set()
    for row in entries:
        if (
            not isinstance(row, dict)
            or type(row.get("id")) is not int
            or row["id"] <= 0
            or row["id"] in ids
            or row.get("kind") not in {"song", "segment"}
            or row.get("audioStatus") not in {"NONE", "PENDING", "RUNNING", "DONE", "FAILED"}
            or not isinstance(row.get("station"), str)
        ):
            raise RuntimeError("Unexpected studio entry; refusing to submit")
        ids.add(row["id"])
    return entries


def summarize(entries):
    counts = {}
    for row in entries:
        if row.get("isActive") is not True:
            continue
        counts.setdefault(row["station"], Counter())[
            row["kind"] + ":" + row["audioStatus"]
        ] += 1
    return {station: dict(totals) for station, totals in sorted(counts.items())}


def never_rendered(row):
    return (
        row.get("isActive") is True
        and row["kind"] == "song"
        and row["audioStatus"] == "NONE"
        and row.get("audioJobId") is None
        and row.get("audioArtImageId") is None
    )


def pending_ids(entries):
    return {
        row["id"] for row in entries
        if row["kind"] == "song" and row["audioStatus"] in IN_FLIGHT
    }


def catalog_candidates(entries):
    candidates = []
    for station, target in CATALOG_TARGETS.items():
        songs = [
            row for row in entries
            if row.get("isActive") is True and row["kind"] == "song"
            and row["station"] == station
        ]
        covered = sum(row["audioStatus"] in COVERED for row in songs)
        remaining = max(0, target - covered)
        eligible = sorted(
            (row for row in songs if never_rendered(row)),
            key=lambda row: (row.get("sortOrder", 0), row["id"]),
        )
        candidates.extend(eligible[:remaining])
    return candidates


def batch(request, station, limit, apply=False, report=print):
    if not re.fullmatch(r"[a-z0-9-]+", station) or not 1 <= limit <= MAX_BATCH:
        raise ValueError("Invalid station or batch size")
    entries = inventory(request)
    report(json.dumps({"inventory": summarize(entries)}, sort_keys=True))
    if station == "catalog":
        candidates = catalog_candidates(entries)
        target = sum(CATALOG_TARGETS.values())
    else:
        active = [
            row for row in entries
            if row.get("isActive") is True and row["station"] == station
        ]
        if not active:
            raise RuntimeError("Station absent from active studio inventory")
        songs = [row for row in active if row["kind"] == "song"]
        target = len(songs)
        candidates = sorted(
            (row for row in songs if never_rendered(row)),
            key=lambda row: (row.get("sortOrder", 0), row["id"]),
        )
    inflight = len(pending_ids(entries))
    candidates = candidates[:max(0, min(limit, MAX_IN_FLIGHT - inflight))]
    report(json.dumps({"station": station, "authoredSongs": target,
                       "inFlight": inflight, "inFlightCap": MAX_IN_FLIGHT,
                       "candidateIds": [row["id"] for row in candidates],
                       "apply": apply}))
    receipts = []
    if not apply:
        return receipts
    for row in candidates:
        # Re-read immediately before each POST. Include locally accepted jobs
        # even if a subsequent inventory has not reflected the new state.
        fresh = inventory(request)
        by_id = {entry["id"]: entry for entry in fresh}
        pending = pending_ids(fresh) | {
            receipt["entryId"] for receipt in receipts
            if by_id.get(receipt["entryId"], {}).get("audioStatus") not in {"DONE", "FAILED"}
        }
        if len(pending) >= MAX_IN_FLIGHT:
            report(json.dumps({"paused": "radio music in-flight cap"}))
            break
        current = by_id.get(row["id"])
        if not current or current["station"] != row["station"] or not never_rendered(current):
            report(json.dumps({"entryId": row["id"], "skipped": "state changed"}))
            continue
        if station == "catalog" and current["id"] not in {
            candidate["id"] for candidate in catalog_candidates(fresh)
        }:
            report(json.dumps({"entryId": row["id"], "skipped": "target covered"}))
            continue
        result = request("POST", f"/api/slime-radio/{row['id']}/render")
        entry = result.get("entry") if isinstance(result, dict) else None
        job_id = entry.get("audioJobId") if isinstance(entry, dict) else None
        if type(job_id) is not int or job_id <= 0 or entry.get("id") != row["id"]:
            raise RuntimeError("No confirmed ArtJob receipt; stopping without retry")
        receipt = {"entryId": row["id"], "artJobId": job_id,
                   "status": entry.get("audioStatus")}
        receipts.append(receipt)
        report(json.dumps(receipt))
    return receipts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--station", default="kind-fm")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if args.station == "catalog" and datetime.now(timezone.utc).date() >= CATALOG_END:
        print("Finite catalog drain window ended; no submissions attempted")
        return 0
    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN unavailable; no submissions attempted", file=sys.stderr)
        return 1
    try:
        receipts = batch(api_client(token), args.station, args.limit, args.apply)
        print(json.dumps({"confirmedSubmissions": len(receipts)}))
    except (RuntimeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
