import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_plumber_lantern_delivery as audit


def test_committed_ledger_and_read_only_request():
    keys = list(audit.COURSES)
    assert len(keys) == 9
    assert audit.base.checked_keys(audit.LEDGERS, table=audit.COURSES) == keys
    calls = []

    def request(method, endpoint, body, timeout):
        calls.append(body)
        assert method == "POST"
        assert endpoint == audit.base.ENDPOINT
        return 200, {"success": True, "data": {"results": [
            {"key": key, "artJobId": job, "artImageId": image,
             "url": audit.base.runtime_path(key, audit.COURSES),
             "status": "would-write", "sha256": "a" * 64}
            for key, (_, _, job, image) in audit.COURSES.items()
        ]}}

    result = audit.preflight(request=request)
    assert calls == [{"keys": keys, "write": False}]
    assert result["preflightOk"] and not result["complete"]
    assert not any(row["verified"] for row in result["results"])


def test_cli_refuses_write_flag():
    with pytest.raises(SystemExit) as exc:
        audit.main(["--report", "unused.json", "--write"])
    assert exc.value.code == 2


def test_failed_endpoint_is_not_complete():
    report = audit.preflight(request=lambda *a, **k: (500, None))
    assert not report["preflightOk"] and not report["complete"]
