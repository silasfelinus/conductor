import io
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_plumber_world1_media as audit


def fixture():
    data = io.BytesIO()
    Image.new("RGB", (64, 64), "blue").save(data, "WEBP")
    return data.getvalue()


class Response(io.BytesIO):
    status = 200
    headers = {
        "Content-Type": "image/webp",
        "Last-Modified": "Thu, 03 Dec 2026 20:00:00 GMT",
    }


def job(asset):
    job_id, image, suffix, request_id = asset
    return {
        "id": job_id,
        "status": "DONE",
        "artImageId": image or 12345,
        "createdAt": "2026-12-02T20:00:00Z",
        "payload": {
            "conductorRequest": {
                "id": request_id,
                "imagePath": "public" + audit.ROOT + suffix,
                "targetRepo": audit.TARGET_REPO,
            },
        },
    }


def test_all_five_receipts():
    assert len(audit.ASSETS) == 5
    for asset in audit.ASSETS:
        def fetch(request, timeout):
            assert request.full_url == "https://kindrobots.org" + audit.ROOT + asset[2]
            assert not request.headers
            return Response(fixture())

        result = audit.audit_asset(asset, lambda _: job(asset), fetch)
        assert result["status"] == "destination_verified"
        assert result["width"] == 64
        assert len(result["sha256"]) == 64


def test_identity_and_stale_or_invalid_media():
    asset = audit.ASSETS[0]
    wrong = job(asset)
    wrong["payload"]["conductorRequest"]["id"] = "other"
    assert audit.audit_asset(asset, lambda _: wrong)["status"] == "request_identity_mismatch"
    assert audit.audit_asset(asset, lambda _: None)["status"] == "job_unverified"
    stale = Response(fixture())
    stale.headers = {**stale.headers, "Last-Modified": "Tue, 01 Dec 2026 20:00:00 GMT"}
    assert audit.audit_asset(asset, lambda _: job(asset), lambda *a, **k: stale)["status"] == "media_stale"
    assert audit.audit_asset(asset, lambda _: job(asset), lambda *a, **k: Response(b"not webp"))["status"] == "media_unverified"
    boss = audit.ASSETS[3]
    wrong = job(boss)
    wrong["artImageId"] = 1
    assert audit.audit_asset(boss, lambda _: wrong)["status"] == "source_mismatch"
