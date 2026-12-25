"""Fake transport and GPU admission only: no production calls or engine work."""
from contextlib import contextmanager
from datetime import datetime, timezone
import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "relay_text_job", Path(__file__).resolve().parents[1] / "ops/home-server/relay_text_job.py"
)
worker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(worker)

TOKEN = "01234567-89ab-4cde-8f01-23456789abcd"
NOW = datetime(2026, 12, 12, tzinfo=timezone.utc)
JOB = {"id": 7, "attempt": 1, "leaseToken": TOKEN, "provider": "ollama", "model": "m",
       "request": {"messages": []}, "deadlineAt": None}
RESULT = {"provider": "ollama", "model": "m", "text": "private"}


class Rig:
    def __init__(self):
        self.calls = []
        self.held = False
        self.admitted = True
        self.job = JOB.copy()
        self.cancel = False
        self.lose = False
        self.executions = 0

    @contextmanager
    def admission(self):
        self.held = self.admitted
        try:
            yield self.admitted
        finally:
            self.held = False

    def post(self, body):
        assert self.held
        self.calls.append(body)
        op = body["operation"]
        if op == "claim":
            return 200, {"success": True, "data": {"job": self.job}}
        assert body["id"] == 7 and body["leaseToken"] == TOKEN
        if op == "heartbeat":
            if self.lose:
                return 409, {}
            data = {"cancelRequested": self.cancel, "leaseExpiresAt": "2026-12-12T00:05:00Z"}
        else:
            data = {"id": 7, "status": "DONE" if op == "complete" else "FAILED"}
        return 200, {"success": True, "data": data}

    def execute(self, job, checkpoint):
        assert self.held and job == JOB
        self.executions += 1
        checkpoint()
        return RESULT

    def run(self, **overrides):
        args = dict(enabled=True, admission=self.admission, post=self.post,
                    execute=self.execute, worker_id="relay", models={"ollama": ["m"]},
                    now=lambda: NOW)
        args.update(overrides)
        return worker.run_one_text_job(**args)

    def ops(self):
        return [body["operation"] for body in self.calls]


def test_disabled_and_denied_do_not_claim():
    rig = Rig()
    assert rig.run(enabled=False) == "disabled"
    rig.admitted = False
    assert rig.run() == "not-admitted"
    assert rig.calls == []


def test_single_local_capability_and_success():
    rig = Rig()
    assert rig.run() == "done"
    assert rig.ops() == ["claim", "heartbeat", "heartbeat", "heartbeat", "complete"]
    assert rig.calls[0]["providers"] == ["ollama"]
    assert rig.calls[0]["models"] == ["m"]
    assert not rig.held and rig.executions == 1


def test_empty_and_cloud_refused():
    rig = Rig()
    with pytest.raises(ValueError):
        rig.run(models={"openai": ["m"]})
    assert rig.calls == []
    rig.job = None
    assert rig.run() == "empty"
    assert rig.ops() == ["claim"]


def test_cancel_before_execution():
    rig = Rig()
    rig.cancel = True
    assert rig.run() == "cancelled"
    assert rig.executions == 0
    assert rig.calls[-1]["cancelled"] is True


def test_lease_loss_does_not_publish():
    rig = Rig()
    rig.lose = True
    with pytest.raises(worker.LeaseLost):
        rig.run()
    assert rig.ops() == ["claim", "heartbeat"]


def test_executor_error_is_redacted():
    rig = Rig()

    def fail(job, checkpoint):
        raise worker.ExecutionFailed("secret prompt")

    assert rig.run(execute=fail) == "failed"
    assert rig.calls[-1]["retryable"] is True
    assert "secret prompt" not in str(rig.calls)


def test_uncertain_cleanup_is_not_reported_as_safe():
    rig = Rig()

    def fail(job, checkpoint):
        raise RuntimeError("cleanup uncertain")

    with pytest.raises(RuntimeError, match="cleanup uncertain"):
        rig.run(execute=fail)
    assert rig.ops() == ["claim", "heartbeat"]


def test_deadline_stops_before_engine():
    rig = Rig()
    rig.job["deadlineAt"] = "2026-12-11T23:59:00Z"
    assert rig.run() == "expired"
    assert rig.executions == 0
    assert rig.calls[-1]["retryable"] is False

def test_latency_correlates_confirmed_attempt_without_private_data():
    rig = Rig()
    logs = []
    clock = iter([10, 12]).__next__
    assert rig.run(log=logs.append, clock=clock) == "done"
    assert logs == [
        "text latency: job=7 attempt=1 phase=claim ms=0 residency=unknown",
        "text first heartbeat: job=7 http=200 lease_expiry=valid remaining_ms=300000",
        "text latency: job=7 attempt=1 phase=durable_done ms=2000 residency=unknown",
    ]
    assert TOKEN not in str(logs) and "private" not in str(logs)


def test_unconfirmed_completion_never_logs_done():
    rig = Rig()
    post = rig.post
    logs = []
    def uncertain(body):
        if body["operation"] == "complete":
            return 503, {}
        return post(body)
    with pytest.raises(worker.LeaseLost):
        rig.run(log=logs.append, post=uncertain)
    assert len(logs) == 2 and "phase=claim" in logs[0]
    assert logs[1] == "text first heartbeat: job=7 http=200 lease_expiry=valid remaining_ms=300000"


def test_diagnostic_writer_failure_does_not_change_job():
    rig = Rig()
    def fail(_line):
        raise OSError("log unavailable")
    assert rig.run(log=fail) == "done"


def test_latency_ignores_invalid_attempt_identity_and_phase():
    logs = []
    worker.emit_text_latency(logs.append, {**JOB, "attempt": TOKEN}, "claim", 0)
    worker.emit_text_latency(logs.append, JOB, TOKEN, 0)
    assert not logs


def test_first_heartbeat_logs_only_status_and_expiry_once():
    logs = []
    rig = Rig()
    assert rig.run(log=logs.append) == "done"
    seen = [line for line in logs if line.startswith("text first heartbeat:")]
    assert seen == ["text first heartbeat: job=7 http=200 lease_expiry=valid remaining_ms=300000"]
    assert all(TOKEN not in line and RESULT["text"] not in line for line in seen)


@pytest.mark.parametrize(("response", "expected"), [
    (None, "http=none lease_expiry=missing"),
    ((409, {"message": TOKEN}), "http=409 lease_expiry=missing"),
    ((200, {"success": True, "data": {"leaseExpiresAt": TOKEN}}), "http=200 lease_expiry=invalid"),
    ((200, {"success": True, "data": {"leaseExpiresAt": "2026-12-11T23:59:59Z"}}),
     "http=200 lease_expiry=expired remaining_ms=-1000"),
])
def test_first_heartbeat_reports_failed_receipt_without_private_values(response, expected):
    rig = Rig()
    lines = []

    def post(body):
        if body["operation"] != "heartbeat":
            return rig.post(body)
        if response is None:
            raise OSError(TOKEN)
        return response

    with pytest.raises(worker.LeaseLost):
        rig.run(post=post, log=lines.append)
    assert f"text first heartbeat: job=7 {expected}" in lines
    assert all(TOKEN not in line for line in lines)
    assert rig.executions == 0
