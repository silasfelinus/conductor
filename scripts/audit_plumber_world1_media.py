"""Read-only delivery receipts for the five outstanding Bluebell assets.

This never submits jobs, writes production media, or approves visual curation.
It checks exact recorded DONE jobs and downloads only their expected runtime
URLs. A live decoded WebP and newer timestamp are evidence of destination
delivery, not proof of pixel identity or artistic quality.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import urllib.error
import urllib.request

from PIL import Image

from consume_art_requests import fetch_job
from audit_memory_dungeon_art_delivery import assess_media_headers, job_identity

ROOT = "/images/arcade/save-the-plumber/"
TARGET_REPO = "silasfelinus/kind_robots"
# (job ID, pinned ArtImage ID when known, runtime suffix, request ID)
ASSETS = (
    (80663, None, "enemies/teacup-haunt.webp", "save-the-plumber-world1-teacup-haunt"),
    (80666, None, "enemies/wallpaper-shade.webp", "save-the-plumber-world1-wallpaper-shade"),
    (80664, None, "props/bluebell-bloom.webp", "save-the-plumber-world1-bluebell-bloom"),
    (77542, 280876, "bosses/foreman-flange-idle.webp", None),
    (77543, 280877, "bosses/foreman-flange-tell.webp", None),
)
MAX_BYTES = 12 * 1024 * 1024


def inspect_image(data: bytes) -> dict:
    with Image.open(io.BytesIO(data)) as image:
        if image.format != "WEBP" or image.width < 1 or image.height < 1:
            raise ValueError("Expected a decoded WebP")
        image.load()
        return {
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
            "width": image.width,
            "height": image.height,
        }


def audit_asset(asset, get_job=fetch_job, opener=urllib.request.urlopen):
    job_id, expected_image, suffix, request_id = asset
    path = ROOT + suffix
    result = {"jobId": job_id, "path": path, "status": "job_unverified"}
    job = get_job(job_id)
    if not job or job.get("id") != job_id or job.get("status") != "DONE":
        return result
    image_id = job.get("artImageId")
    if not isinstance(image_id, int) or image_id <= 0:
        return result
    result["artImageId"] = image_id
    if expected_image is not None and image_id != expected_image:
        result["status"] = "source_mismatch"
        return result
    if request_id is not None and job_identity(job) != (
        request_id, "public" + path, TARGET_REPO
    ):
        result["status"] = "request_identity_mismatch"
        return result

    # Public runtime URL only. Never forward the API credential to a media URL.
    url = "https://kindrobots.org" + path
    result["url"] = url
    try:
        with opener(urllib.request.Request(url), timeout=20) as response:
            if response.status != 200:
                result["status"] = "media_http_failure"
                return result
            status = assess_media_headers(
                response.headers, job.get("createdAt"), path
            )
            if status != "delivered":
                result["status"] = status
                return result
            data = response.read(MAX_BYTES + 1)
            if not data or len(data) > MAX_BYTES:
                result["status"] = "invalid_media_size"
                return result
            result.update(inspect_image(data))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        result["status"] = "media_unverified"
        return result
    result["status"] = "destination_verified"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if not os.environ.get("KR_API_TOKEN"):
        print("ArtJob credential unavailable; no delivery claim.")
        return 2
    results = [audit_asset(asset) for asset in ASSETS]
    report = {"total": len(ASSETS), "results": results}
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for result in results:
        print(json.dumps(result, sort_keys=True))
    return 0 if all(r["status"] == "destination_verified" for r in results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
