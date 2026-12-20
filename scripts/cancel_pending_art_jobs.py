#!/usr/bin/env python3
"""Cancel a fixed list of Kind Robots ArtJobs, but only those still PENDING.

Reads a YAML list (`jobs: [{id: ...}]`, plus a `reason`), checks each job's current status
through GET /api/art/queue/<id>, and cancels it through POST /api/art/queue/<id>/cancel only
when it is PENDING. Jobs that are RUNNING, DONE, FAILED or already CANCELLED are left alone,
because the cancel endpoint would also stop a running render. Dry-run by default; pass --live.
Prints one line per job and a summary, and writes the summary to $GITHUB_STEP_SUMMARY if set.
"""

import argparse
import urllib.error
import collections
import os
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import consume_art_queue as consumer  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("list_file")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()

    data = yaml.safe_load(Path(args.list_file).read_text(encoding="utf-8")) or {}
    reason = str(data.get("reason") or "Cancelled by conductor cancel list.")
    ids = [int(row["id"]) for row in data.get("jobs") or []]
    if not ids:
        print("no jobs listed")
        return 1
    if args.live and not consumer.KR_API_TOKEN:
        print("KR_API_TOKEN is not set")
        return 1

    tally = collections.Counter()
    errors = 0
    for job_id in ids:
        try:
            status_code, response = consumer.http_json("GET", f"{consumer.KR_BASE_URL}/api/art/queue/{job_id}")
        except urllib.error.URLError as exc:
            status_code, response = f"unreachable: {exc.reason}", None
        if status_code != 200 or not response or not response.get("success"):
            print(f"{job_id}: lookup failed (HTTP {status_code})")
            tally["lookup-failed"] += 1
            errors += 1
            continue
        current = ((response.get("data") or {}).get("job") or {}).get("status")
        if current != "PENDING":
            print(f"{job_id}: skipped ({current})")
            tally[f"skipped-{current}"] += 1
            continue
        if not args.live:
            print(f"{job_id}: would cancel (PENDING)")
            tally["would-cancel"] += 1
            continue
        status_code, response = consumer.http_json(
            "POST", f"{consumer.KR_BASE_URL}/api/art/queue/{job_id}/cancel", {"reason": reason}
        )
        if status_code == 200 and response and response.get("success"):
            print(f"{job_id}: cancelled")
            tally["cancelled"] += 1
        else:
            print(f"{job_id}: cancel failed (HTTP {status_code}: {response and response.get('message')})")
            tally["cancel-failed"] += 1
            errors += 1

    summary = ", ".join(f"{k}={v}" for k, v in sorted(tally.items()))
    print(f"SUMMARY: {len(ids)} listed; {summary}")
    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with open(step_summary, "a", encoding="utf-8") as handle:
            handle.write(f"Cancel list {args.list_file}: {len(ids)} listed; {summary}\n")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
