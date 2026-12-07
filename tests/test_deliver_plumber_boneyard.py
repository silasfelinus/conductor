import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import deliver_plumber_boneyard as delivery

KEYS = list(delivery.BONEYARD)


def _copy_ledgers(tmp_path, mutate=None):
    out = []
    for ledger in delivery.LEDGERS:
        document = yaml.safe_load(ledger.read_text())
        if mutate:
            mutate(document)
        target = tmp_path / ledger.name
        target.write_text(yaml.safe_dump(document))
        out.append(target)
    return out


def _receipts(status, digest="a" * 64):
    return {"success": True, "data": {"results": [
        {"key": key, "artJobId": job, "artImageId": image,
         "url": delivery.runtime_path(key), "status": status, "sha256": digest}
        for key, (_n, _p, job, image) in delivery.BONEYARD.items()
    ]}}


def test_committed_ledger_authorizes_the_three_kept_tiles():
    assert delivery.checked_keys(delivery.LEDGERS, True, delivery.APPROVAL) == KEYS
    assert KEYS == ["boneyardHull", "boneyardNest", "boneyardGhostHull"]


def test_rejected_first_renders_are_never_sources():
    subjects = delivery.base.load_subjects(delivery.LEDGERS)
    for key in ("boneyard-nest-wicker", "boneyard-ghost-hull"):
        assert not delivery.base.lane_kept(subjects[key])
    pinned = {subject for subject, *_ in delivery.BONEYARD.values()}
    assert pinned == {"boneyard-hull-planks", "boneyard-nest-wicker-redo",
                      "boneyard-ghost-hull-redo"}
    assert not {job for *_, job, _image in delivery.BONEYARD.values()} & {80991, 80992}


def test_write_requires_explicit_approval():
    with pytest.raises(ValueError, match="approval"):
        delivery.checked_keys(delivery.LEDGERS, True, "")


def test_unreviewed_or_rejected_lane_cannot_write(tmp_path):
    def unreview(document):
        for subject in document["subjects"]:
            subject.pop("verdict", None)
            subject["review"] = {"krea2": "REJECT: visible seams"}
    ledgers = _copy_ledgers(tmp_path, unreview)
    assert delivery.checked_keys(ledgers) == KEYS
    with pytest.raises(ValueError, match="KEEP"):
        delivery.checked_keys(ledgers, True, delivery.APPROVAL)


def test_keep_for_other_lane_does_not_authorize(tmp_path):
    def zimage_only(document):
        for subject in document["subjects"]:
            subject["verdict"] = "keep zimage: other lane"
            subject["review"] = {"zimage": "KEEP"}
    ledgers = _copy_ledgers(tmp_path, zimage_only)
    with pytest.raises(ValueError, match="KEEP"):
        delivery.checked_keys(ledgers, True, delivery.APPROVAL)


def test_changed_source_identity_is_rejected(tmp_path):
    def swap(document):
        for subject in document["subjects"]:
            if subject["key"] == "boneyard-hull-planks":
                subject["art"]["krea2"]["art_image_id"] = 1
    ledgers = _copy_ledgers(tmp_path, swap)
    with pytest.raises(ValueError, match="identity"):
        delivery.checked_keys(ledgers)


def test_exact_dry_run_and_reviewed_write_request():
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        assert method == "POST" and endpoint == delivery.ENDPOINT
        return 200, _receipts("would-write")

    report = delivery.export_receipts(False, "", request=request)
    assert report["preflightOk"] and not report["complete"]
    assert calls[0] == {"keys": KEYS, "write": False}
    report = delivery.export_receipts(True, delivery.APPROVAL, request=request)
    assert calls[1]["write"] and calls[1]["curated"]
    assert not report["complete"]


def test_receipt_identity_mismatch_raises():
    payload = _receipts("would-write")
    payload["data"]["results"][0]["artImageId"] = 999

    with pytest.raises(ValueError, match="mismatch"):
        delivery.export_receipts(False, "", request=lambda *a, **k: (200, payload))


def test_failed_endpoint_is_not_preflight_ok():
    report = delivery.export_receipts(False, "", request=lambda *a, **k: (500, None))
    assert not report["preflightOk"] and not report["complete"]


def test_runtime_paths_match_kind_robots_pins():
    assert [delivery.runtime_path(k) for k in KEYS] == [
        "/images/arcade/save-the-plumber/tiles/boneyard-hull-planks.webp",
        "/images/arcade/save-the-plumber/tiles/boneyard-nest-wicker.webp",
        "/images/arcade/save-the-plumber/tiles/boneyard-ghost-hull.webp",
    ]


def test_written_receipt_verifies_live_hash():
    import io
    from PIL import Image
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), (150, 110, 60)).save(buffer, "WEBP")
    data = buffer.getvalue()
    digest = delivery.base.inspect_image(data)["sha256"]

    class Response(io.BytesIO):
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    report = delivery.export_receipts(
        True, delivery.APPROVAL,
        request=lambda *a, **k: (200, _receipts("written", digest)),
        opener=lambda *a, **k: Response(data))
    assert report["complete"] and all(r["verified"] for r in report["results"])
