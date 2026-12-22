import sys
import uuid
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_todos
import serendipity_worker_run as worker


def test_reports_explicit_exact_worker_action():
    attempt = str(uuid.uuid4())
    receipt = {"id": 9, "userId": 2, "state": "STARTED", "at": "2026-12-22T00:00:00Z"}
    with patch.object(worker, "request_json", return_value=receipt) as request:
        assert worker.report(9, 2, "start", attempt, "synthetic") == receipt
        request.assert_called_once_with(
            f"{fetch_todos.DISPATCH_URL}/9/run",
            "synthetic",
            payload={"userId": 2, "action": "start", "attempt": attempt},
        )


def test_mismatch_never_falls_back():
    attempt = str(uuid.uuid4())
    with patch.object(worker, "request_json", return_value={"id": 9, "userId": 3}) as request:
        with pytest.raises(ValueError):
            worker.report(9, 2, "done", attempt, "synthetic")
        assert request.call_count == 1


def test_missing_worker_queue_does_not_bypass_dispatch_attribution():
    with patch.object(fetch_todos, "read_queue", side_effect=[
        [
            {"id": 9, "serendipityRequestKey": "serendipity:2:request:0"},
            {"id": 10},
        ],
        [],
    ]):
        assert fetch_todos.collect_todos("synthetic") == [{"id": 10}]
