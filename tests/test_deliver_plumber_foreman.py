import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import deliver_plumber_foreman as delivery


def test_pending_review_cannot_write(tmp_path):
    document = yaml.safe_load(delivery.LEDGER.read_text())
    for subject in document['subjects']:
        subject.pop('verdict', None)
    ledger = tmp_path / 'pending.yaml'
    ledger.write_text(yaml.safe_dump(document))
    assert delivery.checked_keys(ledger) == ['foremanIdle', 'foremanTell']
    with pytest.raises(ValueError, match='approval'):
        delivery.checked_keys(ledger, True)
    with pytest.raises(ValueError, match='KEEP'):
        delivery.checked_keys(ledger, True, delivery.APPROVAL)


def test_exact_dry_run_and_reviewed_write(tmp_path):
    document = yaml.safe_load(delivery.LEDGER.read_text())
    for subject in document["subjects"]:
        subject["verdict"] = "keep: reviewed original render"
    ledger = tmp_path / "reviewed.yaml"
    ledger.write_text(yaml.safe_dump(document))
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        assert method == "POST" and endpoint == delivery.ENDPOINT
        return 200, {"success": True, "data": {"results": [
            {"key": key, "artJobId": job, "artImageId": image,
             "url": "/images/arcade/save-the-plumber/bosses/" + name + ".webp",
             "status": "would-write", "sha256": "a" * 64}
            for key, (name, job, image) in delivery.POSES.items()
        ]}}

    report = delivery.export_receipts(False, "", request=request)
    assert report["preflightOk"] and not report["complete"]
    assert calls[0] == {"keys": ["foremanIdle", "foremanTell"], "write": False}
    report = delivery.export_receipts(True, delivery.APPROVAL, ledger, request=request)
    assert not report["complete"]
    assert calls[1]["write"] and calls[1]["curated"]
