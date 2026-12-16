#!/usr/bin/env python3
"""One-time owner-approved publication of exactly 40 Kind Tarot room images.

Silas explicitly approved public visibility of this rendered batch on 2026-12-16.
The historical generation manifest stays private-by-default. No other images,
ArtJobs, deck recipes, runtime access filters, or image data are changed.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request

import yaml

BASE = "https://kindrobots.org"
LEDGER = Path(__file__).with_name("READER-WORLDS-1.yaml")
READERS = ("celestine", "sprocket", "nocturne", "cosmic-rebel")
SLOTS = (
    "scenes-hero", "scenes-readings", "scenes-horoscope", "scenes-chart",
    "scenes-deck", "scenes-collection", "scenes-journal", "scenes-circle",
    "ornaments-reading-mat", "ornaments-frame",
)
APPROVED = {
    f"{reader}-{slot}": (83925 + i * 10 + j, 290132 + i * 10 + j)
    for i, reader in enumerate(READERS)
    for j, slot in enumerate(SLOTS)
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def verify_ledger():
    ledger = yaml.safe_load(LEDGER.read_text(encoding="utf-8"))
    require(ledger["project_slug"] == "tarot-studio", "Wrong project")
    require(ledger["is_public"] is False, "Original intake privacy changed")
    require(ledger["is_mature"] is False, "Unexpected mature ledger")
    actual = {}
    for row in ledger["subjects"]:
        lane = row["lane"]
        receipt = row["art"][lane]
        require(receipt["status"] == "DONE", "Incomplete render")
        require(row["key"] not in actual, "Duplicate ledger key")
        actual[row["key"]] = (row["jobs"][lane], receipt["art_image_id"])
    require(actual == APPROVED, "Ledger differs from owner-approved batch")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request(path, *, token=None, body=None, label):
    parts = urllib.parse.urlsplit(path)
    require(
        path.startswith("/") and not parts.netloc and not parts.scheme,
        f"{label}: invalid relative path",
    )
    headers = {"Accept": "application/json", "User-Agent": "conductor-tarot-approval/1"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(body).encode() if body is not None else None,
        method="PATCH" if body is not None else "GET",
        headers=headers,
    )
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=45) as response:
            return response.headers.get_content_type(), response.read()
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"{label}: HTTP {exc.code}") from None
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"{label}: {type(exc).__name__}") from None


def api(path, *, token=None, body=None, label):
    _, raw = request(path, token=token, body=body, label=label)
    result = json.loads(raw)
    require(result.get("success") is True, f"{label}: rejected")
    return result["data"]


def media_size(path, label, *, token=None):
    require(
        isinstance(path, str)
        and path.startswith(("/images/", "/api/art/image/archive/")),
        f"{label}: missing or invalid image path",
    )
    mime, raw = request(path, token=token, label=label)
    require(mime.startswith("image/") and len(raw) > 1000, f"{label}: invalid media")
    return len(raw)


def publish(call=api, probe=media_size, *, token):
    # Check every job, image and current authenticated delivery before ANY write.
    admin_art = call("/api/tarot/interface-art", token=token, label="Admin art")
    before = []
    for key, (job_id, image_id) in APPROVED.items():
        job = call(
            f"/api/art/queue/{job_id}", token=token, label=f"ArtJob {job_id}"
        )["job"]
        require(
            job["id"] == job_id and job["projectSlug"] == "tarot-studio"
            and job["status"] == "DONE" and job["artImageId"] == image_id,
            f"ArtJob {job_id}: provenance mismatch",
        )
        image = call(
            f"/api/art/image/{image_id}", token=token, label=f"ArtImage {image_id}"
        )
        require(
            image["id"] == image_id and image["isMature"] is False
            and isinstance(image["isPublic"], bool),
            f"ArtImage {image_id}: unexpected metadata",
        )
        # The interface endpoint selects only active, non-mature delivered images.
        probe(admin_art.get(key), f"Preflight {key}", token=token)
        before.append((key, image_id, image["isPublic"]))
    require(len(before) == 40, "Preflight did not cover exactly 40 images")
    print("Preflight passed: all 40 pinned images, jobs and delivered media", flush=True)

    for key, image_id, already_public in before:
        if not already_public:
            updated = call(
                f"/api/art/image/{image_id}", token=token,
                body={"isPublic": True}, label=f"Publish {image_id}",
            )
            require(
                updated["id"] == image_id and updated["isPublic"] is True
                and updated["isMature"] is False and updated["isActive"] is True,
                f"ArtImage {image_id}: unexpected patch receipt",
            )
        print(f"{key}: ArtImage {image_id} {'already public' if already_public else 'published'}", flush=True)

    guest_art = call("/api/tarot/interface-art", label="Guest art")
    paths = set()
    for key, (_, image_id) in APPROVED.items():
        path = guest_art.get(key)
        size = probe(path, f"Guest {key}")
        require(path not in paths, f"Guest {key}: duplicate image path")
        paths.add(path)
        print(f"Guest verified: {key} ArtImage {image_id}, {size} bytes", flush=True)
    print("Verified 40/40 public reader-world images; no other images changed", flush=True)


def self_test():
    # A fake API verifies strict preflight, exact patch scope, guest bytes and replay.
    state = {image_id: False for _, image_id in APPROVED.values()}
    writes = []
    bad_job = [None]

    def fake(path, *, token=None, body=None, label):
        if path == "/api/tarot/interface-art":
            return {
                key: f"/images/{image_id}.webp"
                for key, (_, image_id) in APPROVED.items()
                if token or state[image_id]
            }
        identifier = int(path.rsplit("/", 1)[-1])
        if "/queue/" in path:
            image_id = dict(APPROVED.values())[identifier]
            return {"job": {
                "id": identifier, "projectSlug": "tarot-studio",
                "status": "DONE", "artImageId": image_id if identifier != bad_job[0] else -1,
            }}
        if body is not None:
            require(token == "test-only" and body == {"isPublic": True}, "Unsafe write")
            writes.append(identifier)
            state[identifier] = True
        return {"id": identifier, "isPublic": state[identifier],
                "isMature": False, "isActive": True}

    def fake_probe(path, label, *, token=None):
        require(isinstance(path, str) and path.startswith("/images/"), label)
        identifier = int(path.rsplit("/", 1)[-1].split(".")[0])
        if label.startswith("Preflight "):
            require(token == "test-only", "Private preflight requires auth")
        else:
            require(token is None, "Guest verification must be anonymous")
            require(state[identifier], "Private image not readable as guest")
        return 2048

    bad_job[0] = 83964
    try:
        publish(fake, fake_probe, token="test-only")
    except RuntimeError as exc:
        require("provenance mismatch" in str(exc), "Unexpected preflight failure")
    else:
        raise RuntimeError("Bad last job did not stop the batch")
    require(not writes, "Preflight must complete before the first write")
    bad_job[0] = None
    publish(fake, fake_probe, token="test-only")
    require(writes == list(range(290132, 290172)), "Write scope mismatch")
    publish(fake, fake_probe, token="test-only")
    require(len(writes) == 40, "Replay performed unnecessary writes")
    print("Offline approval tests passed; no production requests were made.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    verify_ledger()
    if args.apply:
        token = os.environ.get("KR_API_TOKEN", "").strip()
        require(bool(token), "KR_API_TOKEN is not configured")
        publish(token=token)
    else:
        self_test()


if __name__ == "__main__":
    main()
