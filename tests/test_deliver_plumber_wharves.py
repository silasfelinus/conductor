import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import deliver_plumber_wharves as delivery


def test_pending_review_cannot_write(tmp_path):
    document = yaml.safe_load(delivery.LEDGER.read_text())
    for subject in document['subjects']:
        subject['review'] = {'krea2': 'Pending visual review'}
        # A stray noncanonical field must not authorize delivery.
        subject['verdict'] = 'KEEP: not the lane review'
    ledger = tmp_path / 'pending.yaml'
    ledger.write_text(yaml.safe_dump(document))
    assert delivery.checked_keys(ledger) == ['marketStall', 'rainBarrelFull', 'rainBarrelEmpty']
    with pytest.raises(ValueError, match='approval'):
        delivery.checked_keys(ledger, True)
    with pytest.raises(ValueError, match='KEEP'):
        delivery.checked_keys(ledger, True, delivery.APPROVAL)


def test_exact_dry_run_and_reviewed_write(tmp_path):
    document = yaml.safe_load(delivery.LEDGER.read_text())
    for subject in document["subjects"]:
        subject["review"] = {"krea2": "KEEP: reviewed original render"}
    ledger = tmp_path / "reviewed.yaml"
    ledger.write_text(yaml.safe_dump(document))
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        assert method == "POST" and endpoint == delivery.ENDPOINT
        return 200, {"success": True, "data": {"results": [
            {"key": key, "artJobId": job, "artImageId": image,
             "url": "/images/arcade/save-the-plumber/props/" + name + ".webp",
             "status": "would-write", "sha256": "a" * 64}
            for key, (name, job, image) in delivery.POSES.items()
        ]}}

    report = delivery.export_receipts(False, "", request=request)
    assert report["preflightOk"] and not report["complete"]
    assert calls[0] == {"keys": ["marketStall", "rainBarrelFull", "rainBarrelEmpty"], "write": False}
    report = delivery.export_receipts(True, delivery.APPROVAL, ledger, request=request)
    assert not report["complete"]
    assert calls[1]["write"] and calls[1]["curated"]


def test_committed_ledger_authorizes_exact_reviewed_sources():
    assert delivery.checked_keys(delivery.LEDGER, True, delivery.APPROVAL) == [
        "marketStall", "rainBarrelFull", "rainBarrelEmpty",
    ]


def test_malformed_or_rejected_lane_cannot_write(tmp_path):
    document = yaml.safe_load(delivery.LEDGER.read_text())
    ledger = tmp_path / "rejected.yaml"
    for review in ({}, "KEEP", {"krea2": "REROLL"}, {"krea2": "KEEPER? pending"}):
        document["subjects"][0]["review"] = review
        ledger.write_text(yaml.safe_dump(document))
        with pytest.raises(ValueError, match="KEEP"):
            delivery.checked_keys(ledger, True, delivery.APPROVAL)
