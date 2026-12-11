#!/usr/bin/env python3
"""Read-only Superfamous generated art and achievement delivery audit.

Use existing authenticated GET surfaces, never submit, retry or publish jobs.
A missing credential is unavailable, not success. Reports contain identifiers
and outcomes only, not API bodies, credentials or private artwork.
"""
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlsplit

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://kindrobots.org"
LEDGERS = (
    "FRONT-END-ROUND-1", "PROTOTYPE-UI-ROUND-1",
    "PROTOTYPE-CARD-KIT-ROUND-1", "PROTOTYPE-TOKENS-ROUND-1",
    "EVENT-DECK-ROUND-1", "INTERMEDIATE-FORMS-ROUND-1",
    "EVOLUTION-PILOT-ROUND-1", "MISSING-FINAL-FORM-ROUND-1",
)
BADGES = dict(zip(
    ("sealed", "armor", "cast", "borrow", "third-form", "first-win",
     "saint", "menace", "city-lost", "contribution", "self-made", "legacy"),
    range(82101, 82113),
))
MAX_BYTES = 24 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 30_000_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward authorization to a redirected origin."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect())


def media_redirect(url, location, token):
    """Follow only the documented media routes; never leak credentials."""
    target = urljoin(url, location)
    parts = urlsplit(target)
    if (
        parts.scheme != "https"
        or parts.netloc not in ("kindrobots.org", "media.acrocatranch.com")
        or not parts.path.startswith("/images/")
        or parts.fragment
    ):
        raise ValueError("unapproved media redirect")
    # Same-origin /images is itself access-controlled. External media only
    # receives the server-issued URL, never the API credential.
    headers = {"Authorization": "Bearer " + token} if parts.netloc == "kindrobots.org" and token else {}
    return urllib.request.Request(target, headers=headers, method="GET")


def verify_redirect_policy():
    origin = BASE + "/api/art/images/1/file"
    token = "fixture-not-a-secret"
    same = media_redirect(origin, "/images/generated/artimage-1.webp?v=2", token)
    assert same.get_header("Authorization") == "Bearer " + token
    external = media_redirect(same.full_url, "https://media.acrocatranch.com/images/a.webp", token)
    assert not external.has_header("Authorization")
    for bad in ("https://example.org/images/a.webp", "http://kindrobots.org/images/a.webp",
                "https://kindrobots.org@other.test/images/a.webp", "/api/achievements"):
        try:
            media_redirect(origin, bad, token)
        except ValueError:
            pass
        else:
            raise AssertionError("unsafe redirect accepted")


def get(path, token, *, image=False):
    if not path.startswith("/api/") or "://" in path:
        raise ValueError("unexpected API path")
    request = urllib.request.Request(
        BASE + path, headers={"Authorization": "Bearer " + token},
        method="GET",
    )
    for hop in range(4):
        try:
            with OPENER.open(request, timeout=20) as response:
                body = response.read(MAX_BYTES + 1)
                if len(body) > MAX_BYTES:
                    raise ValueError("response exceeds size limit")
                return response.headers.get_content_type(), body
        except urllib.error.HTTPError as error:
            if not image or error.code not in (301, 302, 303, 307, 308) or hop == 3:
                raise
            location = error.headers.get("Location")
            error.close()
            if not location:
                raise ValueError("redirect without destination")
            # Once off-origin, never reattach authorization on a later hop.
            request = media_redirect(request.full_url, location,
                                     token if urlsplit(request.full_url).netloc == "kindrobots.org" and request.has_header("Authorization") else "")
    raise ValueError("too many redirects")


def data(path, token):
    mime, body = get(path, token)
    if mime != "application/json":
        raise ValueError("non-JSON response")
    payload = json.loads(body)
    if not payload.get("success"):
        raise ValueError("API unsuccessful")
    return payload["data"]


def inventory():
    rows = []
    for name in LEDGERS:
        ledger = yaml.safe_load(
            (ROOT / "projects/superfamous/art" / (name + ".yaml")).read_text()
        )
        if ledger["project_slug"] != "superfamous":
            raise ValueError("unexpected project")
        for subject in ledger["subjects"]:
            for lane, receipt in subject.get("art", {}).items():
                image_id = receipt.get("art_image_id")
                if receipt.get("status") != "DONE" or not isinstance(image_id, int) or image_id <= 0:
                    raise ValueError(f"missing render: {subject['key']}/{lane}")
                rows.append({"key": subject["key"], "imageId": image_id})
    if len(rows) != 173 or len({row["imageId"] for row in rows}) != 173:
        raise ValueError("expected 173 unique completed generated images")
    return rows


def decode_image(image_id, token):
    if not isinstance(image_id, int) or image_id <= 0:
        raise ValueError("missing image ID")
    mime, raw = get(f"/api/art/images/{image_id}/file", token, image=True)
    if not mime.startswith("image/"):
        raise ValueError("non-image response")
    with Image.open(BytesIO(raw)) as picture:
        picture.verify()
    with Image.open(BytesIO(raw)) as picture:
        picture.load()
        return list(picture.size)


def result_error(error):
    if isinstance(error, urllib.error.HTTPError):
        return f"http-{error.code}"
    return type(error).__name__


def check_asset(row, token):
    result = dict(row)
    try:
        result["size"] = decode_image(row["imageId"], token)
        result["status"] = "decoded"
    except Exception as error:
        result["status"] = result_error(error)
    return result


def check_badge(code, job_id, catalog, token):
    result = {"code": code, "jobId": job_id}
    try:
        row = catalog.get(code)
        if not row:
            result["status"] = "missing-active-catalog"
            return result
        result["catalogActive"] = True
        image_id = row.get("artImageId")
        result["imageId"] = image_id
        job = data(f"/api/art/queue/{job_id}", token)["job"]
        result["jobStatus"] = job.get("status")
        if job.get("status") != "DONE" or not image_id or image_id != job.get("artImageId"):
            result["status"] = "receipt-or-binding-unconfirmed"
            return result
        result["size"] = decode_image(image_id, token)
        result["status"] = "decoded"
        # The shared strip prefers imagePath if present. Record that separate
        # source needs verification; never request arbitrary credentialed URLs.
        if row.get("imagePath") and row["imagePath"] != f"/api/art/images/{image_id}/file":
            result["alternateImagePath"] = True
    except Exception as error:
        result["status"] = result_error(error)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="store_true")
    args = parser.parse_args()
    verify_redirect_policy()
    rows = inventory()
    if args.inventory:
        print(f"Inventory: {len(rows)} unique completed image IDs; 12 badge job IDs.")
        return 0
    token = os.environ.get("KR_API_TOKEN", "")
    if not token:
        print("UNAVAILABLE: KR_API_TOKEN not configured; no live audit performed.")
        return 2
    try:
        catalog = {row["triggerCode"]: row for row in data("/api/achievements", token)
                   if row.get("triggerCode", "").startswith("superfamous-")}
    except Exception as error:
        print("UNAVAILABLE: achievement catalog:", result_error(error))
        return 2
    with ThreadPoolExecutor(max_workers=4) as pool:
        badges = list(pool.map(lambda item: check_badge("superfamous-" + item[0], item[1], catalog, token), BADGES.items()))
        assets = list(pool.map(lambda row: check_asset(row, token), rows))
    print("SUPERFAMOUS_BADGE_AUDIT " + json.dumps(badges, sort_keys=True))
    print("SUPERFAMOUS_GENERATED_ART_AUDIT " + json.dumps(assets, sort_keys=True))
    good_badges = sum(row["status"] == "decoded" for row in badges)
    good_assets = sum(row["status"] == "decoded" for row in assets)
    print(f"Decoded {good_badges}/12 badge assets; {good_assets}/173 generated assets.")
    print("Scope: actual API raster decode; predecessor static images and visual layering are separate QA.")
    return 0 if good_badges == 12 and good_assets == 173 else 1


if __name__ == "__main__":
    sys.exit(main())
