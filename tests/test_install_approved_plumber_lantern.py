import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import install_approved_plumber_lantern as installer


def test_exact_owner_receipt_and_keeper_ledger():
    installer.check_receipt()
    assert len(installer.EXPECTED["assets"]) == 9


def test_changed_approval_blocks_before_any_request(tmp_path):
    receipt = json.loads(installer.RECEIPT.read_text())
    receipt["assets"][0]["image"] = 999
    file = tmp_path / "wrong.json"
    file.write_text(json.dumps(receipt))

    def request(*args, **kwargs):
        pytest.fail("Invalid receipt must not contact production.")

    with pytest.raises(ValueError, match="exact nine"):
        installer.install(file, request=request)


def test_failed_preflight_never_writes():
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        return 500, None

    report = installer.install(request=request)
    assert not report["complete"]
    assert len(calls) == 1 and calls[0]["write"] is False


def test_successful_preflight_only_writes_exact_pins():
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        return 200, {"success": True, "data": {"results": [
            {"key": item["key"], "artJobId": item["job"],
             "artImageId": item["image"], "url": item["path"],
             "status": "would-write", "sha256": "a" * 64}
            for item in installer.EXPECTED["assets"]
        ]}}

    report = installer.install(request=request)
    keys = list(installer.audit.COURSES)
    assert calls == [
        {"keys": keys, "write": False},
        {"keys": keys, "write": True, "curated": True},
    ]
    assert not report["complete"]
