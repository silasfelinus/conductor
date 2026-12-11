"""Worker pickup and completion contract, with no real network or credentials."""
import importlib
import sys
import urllib.error
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
fetch = importlib.import_module("fetch_todos")
complete = importlib.import_module("complete_todo")


def row(todo_id, user_id, priority="NORMAL", status="OPEN"):
    return {"id": todo_id, "userId": user_id, "title": "fixture", "priority": priority, "status": status}


def http_error(code):
    return urllib.error.HTTPError("https://fixture.invalid", code, "fixture", {}, None)


def test_combines_deduplicates_and_prioritizes_family_requests():
    with patch.object(fetch, "request_json", side_effect=[
        [row(1, 1), row(4, 1), row(8, 1, status="DONE")],
        [row(4, 1), row(6, 12, "HIGH"), row(9, 13, "LOW")],
    ]):
        todos = fetch.collect_todos("fixture")
    assert [t["id"] for t in todos] == [6, 4, 1, 9]
    assert todos[0]["userId"] == 12
    assert todos[1]["dispatchSource"] == "serendipity"
    assert todos[2]["dispatchSource"] == "account"


def test_old_deployment_keeps_legacy_queue():
    with patch.object(fetch, "request_json", side_effect=[[row(1, 1)], http_error(404)]):
        assert [t["id"] for t in fetch.collect_todos("fixture")] == [1]


def test_dispatch_without_requester_is_rejected():
    with patch.object(fetch, "request_json", return_value=[row(1, None)]):
        assert fetch.read_queue(fetch.DISPATCH_URL, "fixture", dispatched=True) == []


def test_explicit_completion_uses_scoped_route_only():
    with patch.object(complete, "request_json", return_value=row(9, 13, status="DONE")) as req:
        complete.complete(9, "fixture", dispatched=True)
    req.assert_called_once_with(f"{fetch.DISPATCH_URL}/9", "fixture", payload={"status": "DONE"})


def test_legacy_404_falls_back_only_to_scoped_route():
    with patch.object(complete, "request_json", side_effect=[http_error(404), row(9, 13, status="DONE")]) as req:
        complete.complete(9, "fixture")
    assert [call.args[0] for call in req.call_args_list] == [f"{fetch.API_URL}/9", f"{fetch.DISPATCH_URL}/9"]


@pytest.mark.parametrize("failure", [http_error(403), http_error(500), TimeoutError()])
def test_ambiguous_failure_does_not_trigger_second_write(failure):
    with patch.object(complete, "request_json", side_effect=failure) as req:
        with pytest.raises(Exception):
            complete.complete(9, "fixture")
        assert req.call_count == 1


def test_receipt_must_match_requested_id_and_done():
    for data in [row(8, 13, status="DONE"), row(9, 13)]:
        with patch.object(complete, "request_json", return_value=data):
            with pytest.raises(ValueError):
                complete.complete(9, "fixture", dispatched=True)


def test_redirect_is_never_followed():
    assert fetch.NoRedirect().redirect_request(None, None, 302, "", {}, "https://fixture.invalid") is None
