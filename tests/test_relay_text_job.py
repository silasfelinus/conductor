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
    with pytest.raises(worker.LeaseLost, match="refused heartbeat with HTTP 409"):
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
    assert rig.ops() == ["claim", "heartbeat", "fail"]
    assert rig.calls[-1]["retryable"] is True
    assert "cleanup uncertain" not in str(rig.calls)


def test_stuck_engine_hands_the_reply_back_with_its_reason():
    rig = Rig()

    def fail(job, checkpoint):
        raise worker.UnsafeEngineState("Ollama release not verified")

    with pytest.raises(worker.UnsafeEngineState):
        rig.run(execute=fail)
    assert rig.calls[-1]["error"] == "Home engine problem: Ollama release not verified"


def test_stuck_engine_still_reaches_the_scheduler_when_the_site_refuses():
    rig = Rig()

    def fail(job, checkpoint):
        rig.post = lambda body: (409, {})
        raise worker.UnsafeEngineState("Ollama release not verified")

    with pytest.raises(worker.UnsafeEngineState):
        rig.run(execute=fail, post=lambda body: rig.post(body))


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
    t = [0.0]
    with pytest.raises(worker.LeaseLost):
        rig.run(log=logs.append, post=uncertain, clock=lambda: t[0],
                sleep=lambda s: t.__setitem__(0, t[0] + s))
    assert len(logs) == 3 and "phase=claim" in logs[0]
    assert logs[1] == "text first heartbeat: job=7 http=200 lease_expiry=valid remaining_ms=300000"
    assert logs[2] == "text delivery: job=7 waiting for the site to come back"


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


class Flaky(Rig):
    """The site drops `failures` calls of one operation, then recovers."""

    def __init__(self, operation, failures, how="raise", lands=False):
        super().__init__()
        self.operation, self.failures, self.how, self.lands = operation, failures, how, lands
        self.t = 0.0
        self.completed = 0

    def sleep(self, seconds):
        self.t += seconds

    def post(self, body):
        if body["operation"] == "complete" and self.completed:
            self.calls.append(body)
            return 409, {}  # the lease ended with the first completion
        if body["operation"] == self.operation and self.failures:
            self.failures -= 1
            self.calls.append(body)
            if self.lands:
                self.completed += 1
            if self.how == "raise":
                raise OSError("connection refused")
            return self.how, {}
        result = super().post(body)
        if body["operation"] == "complete":
            self.completed += 1
        return result

    def run(self, **overrides):
        return super().run(sleep=self.sleep, clock=lambda: self.t, **overrides)


@pytest.mark.parametrize("how", ["raise", 502, 503])
def test_site_restart_during_generation_does_not_lose_the_reply(how):
    rig = Flaky("heartbeat", 0, how)
    rig.job = {**JOB, "leaseExpiresAt": "2026-12-12T00:05:00Z"}

    def execute(job, checkpoint):
        rig.failures = 2
        checkpoint(preview="half a rep")
        checkpoint()
        return RESULT

    assert rig.run(execute=execute) == "done"
    assert rig.ops()[-1] == "complete"


@pytest.mark.parametrize("how", ["raise", 502])
def test_finished_reply_is_delivered_after_the_site_comes_back(how):
    rig = Flaky("complete", 4, how)
    assert rig.run() == "done"
    assert rig.ops().count("complete") == 5
    assert rig.executions == 1


def test_uncertain_completion_never_claims_success_or_generates_twice():
    rig = Flaky("complete", 1, lands=True)
    with pytest.raises(worker.LeaseLost):
        rig.run()
    assert rig.executions == 1 and "fail" not in rig.ops()


def test_delivery_stops_retrying_when_the_lease_would_be_gone():
    rig = Flaky("complete", 10_000)
    with pytest.raises(worker.LeaseLost):
        rig.run()
    assert 0 < rig.t <= 300


def test_heartbeat_outage_past_the_lease_still_stops():
    rig = Flaky("heartbeat", 10_000)
    instant = [NOW]

    def execute(job, checkpoint):
        raise AssertionError("must not generate without any confirmed lease")

    with pytest.raises(worker.LeaseLost):
        rig.run(execute=execute)
    late = Flaky("heartbeat", 0)

    def slow(job, checkpoint):
        late.failures = 10_000
        instant[0] = datetime(2026, 12, 12, 0, 4, 45, tzinfo=timezone.utc)
        checkpoint()
        raise AssertionError("lease is about to end")

    with pytest.raises(worker.LeaseLost):
        late.run(execute=slow, now=lambda: instant[0])


@pytest.mark.parametrize(("attempt", "field", "expected"), [
    (1, {}, None),
    (1, {"queueWaitMs": 0}, 0),
    (1, {"queueWaitMs": 732}, 732),
    (1, {"queueWaitMs": 30 * 24 * 60 * 60 * 1000}, 2592000000),
    (2, {"queueWaitMs": 732}, None),
    (True, {"queueWaitMs": 732}, None),
    (1, {"queueWaitMs": True}, None),
    (1, {"queueWaitMs": 1.0}, None),
    (1, {"queueWaitMs": -1}, None),
    (1, {"queueWaitMs": 2592000001}, None),
    (1, {"queueWaitMs": "732"}, None),
    (1, {"queueWaitMs": None}, None),
])
def test_optional_server_clock_queue_wait(attempt, field, expected):
    rig = Rig()
    rig.job.update(attempt=attempt, **field)
    logs = []

    def execute(job, checkpoint):
        assert job == rig.job
        checkpoint()
        return RESULT

    assert rig.run(execute=execute, log=logs.append) == "done"
    queue = [line for line in logs if "phase=queue_wait" in line]
    if expected is None:
        assert queue == []
    else:
        assert queue == [
            f"text latency: job=7 attempt=1 phase=queue_wait ms={expected} residency=unknown"
        ]
    assert all(TOKEN not in line and RESULT["text"] not in line for line in logs)


def test_refused_claim_never_records_queue_wait():
    rig = Rig()
    logs = []
    with pytest.raises(worker.LeaseLost, match="refused claim with HTTP 409"):
        rig.run(log=logs.append, post=lambda _: (
            409, {"success": True, "data": {"job": {**JOB, "queueWaitMs": 452}}}
        ))
    assert logs == []