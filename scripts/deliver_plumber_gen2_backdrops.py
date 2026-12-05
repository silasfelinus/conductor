"""Export the fourteen reviewed Gen-2 far skies and arrival vistas via the pinned API.

Kind Robots already references skies 2-8 and vistas 2-8 (kind_robots#6409 and the
GEN2-ROUND-1-FIXES pins), but only the World 1 set was ever written to the media
host, so the others 404 in game. Default mode is a non-mutating export preflight.
Write mode requires a recorded krea2 KEEP verdict for each exact existing source
and explicit delivery approval. No new ArtJobs, overwrites or visibility changes.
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
ART = ROOT / "projects/save-the-plumber/art"
LEDGERS = (ART / "GEN2-ROUND-1.yaml", ART / "GEN2-ROUND-1-FIXES.yaml")
APPROVAL = "APPROVED_CURATED_ART_DELIVERY"
ORIGIN = "https://kindrobots.org"
ENDPOINT = ORIGIN + "/api/admin/save-the-plumber/art-deliver"
LANE = "krea2"
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors
# PLUMBER_DELIVERY_ART in kind_robots utils/arcade/games/savePlumberArtDelivery.ts.
BACKDROPS = {
    "sky2": ("gen2-sky-2-tideglass-marina-fix-2", "skies/world-2", 53866, 260697),
    "sky3": ("gen2-sky-3-lantern-orchard", "skies/world-3", 43401, 251330),
    "sky4": ("gen2-sky-4-clockwork-fair-fix-1", "skies/world-4", 53863, 260694),
    "sky5": ("gen2-sky-5-cloudrail-commons", "skies/world-5", 43413, 251336),
    "sky6": ("gen2-sky-6-crystal-underworks", "skies/world-6", 43419, 251339),
    "sky7": ("gen2-sky-7-night-market-rooftops", "skies/world-7", 43425, 251342),
    "sky8": ("gen2-sky-8-stardrain-citadel", "skies/world-8", 43431, 251345),
    "vista2": ("gen2-vista-2-tideglass-marina", "vistas/world-2", 43397, 251328),
    "vista3": ("gen2-vista-3-lantern-orchard", "vistas/world-3", 43403, 251331),
    "vista4": ("gen2-vista-4-clockwork-fair", "vistas/world-4", 43409, 251334),
    "vista5": ("gen2-vista-5-cloudrail-commons", "vistas/world-5", 43415, 251337),
    "vista6": ("gen2-vista-6-crystal-underworks", "vistas/world-6", 43421, 251340),
    "vista7": ("gen2-vista-7-night-market-rooftops", "vistas/world-7", 43427, 251343),
    "vista8": ("gen2-vista-8-stardrain-citadel", "vistas/world-8", 43433, 251346),
}


def runtime_path(key, table=BACKDROPS):
    return "/images/arcade/save-the-plumber/" + table[key][1] + ".webp"


def lane_kept(subject):
    """True only for a KEEP of the krea2 lane, in either ledger review shape.

    GEN2-ROUND-1 records curation as a subject-level ``verdict: keep krea2: ...``;
    the FIXES ledger records per-lane ``review: {krea2: KEEP ...}``.
    """
    review = subject.get("review")
    if isinstance(review, dict) and re.match(r"^keep\b", str(review.get(LANE, "")).strip(), re.I):
        return True
    verdict = str(subject.get("verdict", "")).strip()
    return bool(re.match(r"^keep\s+" + LANE + r"\b", verdict, re.I))


def load_subjects(ledgers=LEDGERS):
    subjects = {}
    for ledger in ledgers:
        document = yaml.safe_load(Path(ledger).read_text(encoding="utf-8"))
        if document.get("is_public") is not False:
            raise ValueError("Expected original private source ledger")
        for subject in document.get("subjects") or []:
            subjects[subject["key"]] = subject
    return subjects


def checked_keys(ledgers=LEDGERS, write=False, approval="", table=BACKDROPS):
    if write and approval != APPROVAL:
        raise ValueError("Explicit curated delivery approval required")
    subjects = load_subjects(ledgers)
    for name, _path, job, image in table.values():
        subject = subjects.get(name)
        if subject is None:
            raise ValueError("Missing pinned art subject " + name)
        art = (subject.get("art") or {}).get(LANE) or {}
        if ((subject.get("jobs") or {}).get(LANE) != job or art.get("art_image_id") != image
                or art.get("status") != "DONE"):
            raise ValueError("Original pinned art source identity changed: " + name)
        if write and not lane_kept(subject):
            raise ValueError("Every pinned source requires a recorded krea2 KEEP verdict: " + name)
    return list(table)


def export_receipts(write, approval, ledgers=LEDGERS, request=core.http_json,
                    opener=urllib.request.urlopen, table=BACKDROPS):
    keys = checked_keys(ledgers, write, approval, table)
    body = {"keys": keys, "write": write}
    if write:
        body["curated"] = True
    status, payload = request("POST", ENDPOINT, body=body, timeout=180)
    if status != 200 or not isinstance(payload, dict) or payload.get("success") is not True:
        return {"httpStatus": status, "results": [], "complete": False, "preflightOk": False}
    rows = (payload.get("data") or {}).get("results") or []
    if len(rows) != len(keys) or {r.get("key") for r in rows} != set(keys):
        raise ValueError("Unexpected export receipt keys")
    results = []
    for row in rows:
        key = row["key"]
        _name, _path, job, image = table[key]
        path = runtime_path(key, table)
        if (row.get("artJobId"), row.get("artImageId"), row.get("url")) != (job, image, path):
            raise ValueError("Export receipt identity mismatch: " + key)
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


def main(argv=None, table=BACKDROPS, ledgers=LEDGERS, description=__doc__):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args(argv)
    if not os.environ.get("KR_API_TOKEN"):
        print("Art delivery credential unavailable.")
        return 2
    try:
        report = export_receipts(args.write, os.environ.get("DELIVERY_APPROVAL", ""),
                                 ledgers=ledgers, table=table)
    except ValueError as exc:
        print(str(exc))
        return 2
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    return 0 if report.get("complete" if args.write else "preflightOk") else 2


if __name__ == "__main__":
    raise SystemExit(main())
