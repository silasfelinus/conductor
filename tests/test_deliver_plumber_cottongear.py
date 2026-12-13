import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import deliver_plumber_cottongear as delivery


def test_pinned_reviewed_sources():
    assert delivery.base.checked_keys(
        [delivery.LEDGER], True, delivery.base.APPROVAL, delivery.COURSES
    ) == list(delivery.COURSES)


def test_no_write_without_approval_or_keep(tmp_path):
    with pytest.raises(ValueError, match="approval"):
        delivery.deliver(True, "")
    doc = yaml.safe_load(delivery.LEDGER.read_text())
    doc["subjects"][0]["review"] = {"krea2": "REROLL"}
    ledger = tmp_path / "rejected.yaml"
    ledger.write_text(yaml.safe_dump(doc))
    with pytest.raises(ValueError, match="KEEP"):
        delivery.deliver(True, delivery.base.APPROVAL, ledger)


@pytest.mark.parametrize("state", ["would-write", "conflict"])
def test_preflight_before_write(state):
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        return 200, {"success": True, "data": {"results": [
            {"key": key, "artJobId": job, "artImageId": image,
             "url": delivery.base.runtime_path(key, delivery.COURSES),
             "status": state, "sha256": "a" * 64}
            for key, (_, _, job, image) in delivery.COURSES.items()
        ]}}

    result = delivery.deliver(True, delivery.base.APPROVAL, request=request)
    assert calls[0] == {"keys": list(delivery.COURSES), "write": False}
    if state == "conflict":
        assert len(calls) == 1
        assert not result["preflightOk"]
    else:
        assert calls[1] == {
            "keys": list(delivery.COURSES), "write": True, "curated": True,
        }
        assert not result["complete"]
