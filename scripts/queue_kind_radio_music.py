#!/usr/bin/env python3
"""Seed missing canon via the studio and queue a bounded batch of local ACE-Step songs.

No voice synthesis, forced renders, failed-job retries, or direct DB changes.
A transport error stops the batch rather than retrying a possibly accepted POST.
"""
import argparse
from collections import Counter
import json
import os
import re
import sys
import urllib.error
import urllib.request

ORIGIN = "https://kindrobots.org"
MAX_BATCH = 8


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


def batch(request, station, limit, apply=False, report=print):
    if not re.fullmatch(r"[a-z0-9-]+", station) or not 1 <= limit <= MAX_BATCH:
        raise ValueError("Invalid station or batch size")
    entries = inventory(request)
    active = [r for r in entries if r.get("isActive") is True and r["station"] == station]
    if not active:
        raise RuntimeError("Station absent from active studio inventory")
    report(json.dumps({"inventory": summarize(entries)}, sort_keys=True))
    # Preserve all existing jobs, even failed ones. Only never-rendered songs
    # qualify. Pending/finished songs count toward the minimum rotation.
    songs = [r for r in active if r["kind"] == "song"]
    target = len(songs)
    candidates = sorted(
        (r for r in songs if r["audioStatus"] == "NONE" and r.get("audioJobId") is None
         and r.get("audioArtImageId") is None),
        key=lambda r: (r.get("sortOrder", 0), r["id"]),
    )[:limit]
    report(json.dumps({"station": station, "authoredSongs": target,
                       "candidateIds": [r["id"] for r in candidates],
                       "apply": apply}))
    receipts = []
    if not apply:
        return receipts
    for row in candidates:
        # Re-read immediately before each POST to skip entries queued by another
        # operator since selection. This is not a server-side atomic lock.
        current = next((r for r in inventory(request) if r["id"] == row["id"]), None)
        if not current or not (
            current.get("isActive") is True
            and current["station"] == station
            and current["kind"] == "song"
            and current["audioStatus"] == "NONE"
            and current.get("audioJobId") is None
            and current.get("audioArtImageId") is None
        ):
            report(json.dumps({"entryId": row["id"], "skipped": "state changed"}))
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
