"""Export exactly the three reviewed Floating Wharves props using the pinned API.

Default mode is a non-mutating export preflight. Write mode requires a recorded
KEEP verdict for each exact existing source and explicit delivery approval.
No new ArtJobs, overwrites, or ArtImage visibility changes are performed.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import urllib.request

import yaml

import consume_art_queue_core as core
from audit_plumber_world1_media import inspect_image, MAX_BYTES

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "projects/save-the-plumber/art/FLOATING-WHARVES-MARKET.yaml"
APPROVAL = "APPROVED_CURATED_ART_DELIVERY"
ORIGIN = "https://kindrobots.org"
ENDPOINT = ORIGIN + "/api/admin/save-the-plumber/art-deliver"
POSES = {
    "marketStall": ("wharves-market-stall", 80365, 284029),
    "rainBarrelFull": ("wharves-rain-barrel-full", 80366, 284030),
    "rainBarrelEmpty": ("wharves-rain-barrel-empty", 80367, 284031),
}


def checked_keys(ledger, write=False, approval=""):
    document = yaml.safe_load(ledger.read_text(encoding="utf-8"))
    if document["is_public"] is not False:
        raise ValueError("Expected original private source ledger")
    if write and approval != APPROVAL:
        raise ValueError("Explicit curated delivery approval required")
    subjects = {s["key"]: s for s in document["subjects"]}
    for key, job, image in POSES.values():
        subject = subjects[key]
        art = subject["art"]["krea2"]
        if subject["jobs"]["krea2"] != job or art["art_image_id"] != image or art["status"] != "DONE":
            raise ValueError("Original Wharves source identity changed")
        # Art ledgers store per-lane curation under review, not verdict.
        review = subject.get("review") or {}
        verdict = review.get("krea2", "") if isinstance(review, dict) else ""
        if write and not re.match(r"^keep\b", str(verdict).strip(), re.IGNORECASE):
            raise ValueError("All three actual renders require recorded KEEP verdicts")
    return list(POSES)


def export_receipts(write, approval, ledger=LEDGER, request=core.http_json,
                    opener=urllib.request.urlopen):
    keys = checked_keys(ledger, write, approval)
    body = {"keys": keys, "write": write}
    if write:
        body["curated"] = True
    status, payload = request("POST", ENDPOINT, body=body, timeout=120)
    if status != 200 or not isinstance(payload, dict) or payload.get("success") is not True:
        return {"httpStatus": status, "results": [], "complete": False}
    rows = (payload.get("data") or {}).get("results") or []
    if len(rows) != len(keys) or {r.get("key") for r in rows} != set(keys):
        raise ValueError("Unexpected export receipt keys")
    results = []
    for row in rows:
        key = row["key"]
        name, job, image = POSES[key]
        path = "/images/arcade/save-the-plumber/props/" + name + ".webp"
        if (row.get("artJobId"), row.get("artImageId"), row.get("url")) != (job, image, path):
            raise ValueError("Export receipt identity mismatch")
        digest = row.get("sha256")
        state = row.get("status")
        result = {"key": key, "jobId": job, "artImageId": image, "path": path,
                  "status": state, "sha256": digest, "verified": False}
        if state in ("written", "already-delivered", "would-write"):
            if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
                raise ValueError("Expected valid source digest")
            if state != "would-write":
                try:
                    with opener(urllib.request.Request(ORIGIN + path), timeout=20) as response:
                        data = response.read(MAX_BYTES + 1)
                        if response.status == 200 and 0 < len(data) <= MAX_BYTES:
                            info = inspect_image(data)
                            result["verified"] = info["sha256"] == digest
                except (OSError, ValueError):
                    pass
        results.append(result)
    complete = all(r["verified"] for r in results)
    preflight_ok = all(r["verified"] or r["status"] == "would-write" for r in results)
    return {"httpStatus": status, "results": results,
            "complete": complete, "preflightOk": preflight_ok}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if not os.environ.get("KR_API_TOKEN"):
        print("Art delivery credential unavailable.")
        return 2
    try:
        report = export_receipts(args.write, os.environ.get("DELIVERY_APPROVAL", ""))
    except ValueError as exc:
        print(str(exc))
        return 2
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    return 0 if report.get("complete" if args.write else "preflightOk") else 2


if __name__ == "__main__":
    raise SystemExit(main())
