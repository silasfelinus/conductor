#!/usr/bin/env python3
"""Plan, explicitly submit, or inspect the one Mushroom Throne mesh pilot.

No relay claim, GPU work, deployment, flag changes, or secret output.
A lost submission response is reconciled by repeating the same request key.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

ORIGIN = "https://kindrobots.org"
REQUEST_KEY = "holodeck:pilot:mushroom-throne:v1"
SPEC = {"schemaVersion": 1, "profile": "mv-turbo",
        "referenceArtImageId": 290125, "seed": 93723}
MAX_RESPONSE = 64 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def plan():
    return {"requestKey": REQUEST_KEY, "payload": {"media": "mesh-3d",
            "mesh3d": dict(SPEC)}, "priority": 0}


def valid_id(value):
    return type(value) is int and 0 < value <= 2147483647


def request_json(path, token, *, payload=None, opener=None):
    if not isinstance(token, str) or not token.strip() or any(c in token for c in "\r\n"):
        raise ValueError("KR_API_TOKEN missing or invalid")
    if path != "/api/art/queue/mesh-enqueue" and not re.fullmatch(r"/api/art/queue/[1-9][0-9]*", path):
        raise ValueError("Unexpected pilot endpoint")
    req = urllib.request.Request(ORIGIN + path,
        method="POST" if payload is not None else "GET",
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json",
                 "Cache-Control": "no-store"})
    if opener is None:
        opener = urllib.request.build_opener(NoRedirect())
    try:
        with opener.open(req, timeout=30) as resp:
            if resp.status not in ({200, 201} if payload is not None else {200}):
                raise ValueError("Unexpected pilot HTTP response")
            if resp.headers.get_content_type() != "application/json":
                raise ValueError("Unexpected pilot response type")
            raw = resp.read(MAX_RESPONSE + 1)
    except urllib.error.HTTPError as exc:
        raise ValueError(f"Pilot API returned HTTP {exc.code}") from None
    except (OSError, urllib.error.URLError):
        raise ValueError("Pilot API unavailable; reconcile same request key") from None
    if not raw or len(raw) > MAX_RESPONSE:
        raise ValueError("Pilot API response outside bounds")
    try:
        result = json.loads(raw)
    except (ValueError, UnicodeError):
        raise ValueError("Invalid pilot API JSON") from None
    if not isinstance(result, dict) or result.get("success") is not True or not isinstance(result.get("data"), dict):
        raise ValueError("Pilot API did not confirm success")
    return result["data"]


def submit(token, *, opener=None):
    data = request_json("/api/art/queue/mesh-enqueue", token, payload=plan(), opener=opener)
    if not valid_id(data.get("jobId")) or not isinstance(data.get("status"), str) or type(data.get("deduplicated")) is not bool:
        raise ValueError("Invalid pilot submission receipt; reconcile same key")
    return {"jobId": data["jobId"], "status": data["status"],
            "deduplicated": data["deduplicated"], "requestKey": REQUEST_KEY}


def status(job_id, token, *, opener=None):
    if not valid_id(job_id):
        raise ValueError("Invalid pilot ArtJob ID")
    data = request_json(f"/api/art/queue/{job_id}", token, opener=opener)
    job = data.get("job")
    if not isinstance(job, dict) or job.get("id") != job_id:
        raise ValueError("Pilot job identity mismatch")
    payload = job.get("payload")
    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except ValueError:
            raise ValueError("Invalid pilot payload") from None
    if (not isinstance(payload, dict) or payload.get("meshRequestKey") != REQUEST_KEY
            or payload.get("media") != "mesh-3d" or payload.get("mesh3d") != SPEC
            or job.get("projectSlug") != "holodeck" or job.get("engine") != "COMFY"):
        raise ValueError("Requested job is not the Mushroom Throne pilot")
    if not isinstance(job.get("status"), str) or type(job.get("attempts")) is not int:
        raise ValueError("Invalid pilot status")
    report = {"jobId": job_id, "status": job["status"], "attempt": job["attempts"],
              "deliveryConfirmed": False, "catalogApproved": False}
    if job["status"] == "DONE":
        # Kind Robots mesh-complete stores {receipt, deliveryReceiptSha256,
        # catalogApproved}; the attempt identity lives in the nested receipt.
        delivery = payload.get("meshDelivery")
        receipt = delivery.get("receipt") if isinstance(delivery, dict) else None
        if (not isinstance(receipt, dict) or receipt.get("jobId") != job_id
                or receipt.get("attempt") != job["attempts"]
                or receipt.get("referenceArtImageId") != SPEC["referenceArtImageId"]
                or receipt.get("status") != "private-delivery"
                or delivery.get("catalogApproved") is not False
                or not isinstance(delivery.get("deliveryReceiptSha256"), str)
                or not re.fullmatch(r"[a-f0-9]{64}", delivery["deliveryReceiptSha256"])):
            raise ValueError("DONE without matching private delivery receipt")
        report.update(deliveryConfirmed=True, deliveryReceiptSha256=delivery["deliveryReceiptSha256"])
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--submit", action="store_true",
                         help="explicitly submit after host/server readiness gates pass")
    actions.add_argument("--status", type=int, metavar="JOB_ID", help="inspect this exact pilot")
    args = parser.parse_args(argv)
    try:
        if args.submit:
            result = submit(os.environ.get("KR_API_TOKEN"))
        elif args.status is not None:
            result = status(args.status, os.environ.get("KR_API_TOKEN"))
        else:
            result = {"mode": "plan-only", "request": plan(), "submitted": False}
        print(json.dumps(result, indent=2))
        return 0
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
