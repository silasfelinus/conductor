"""Shared GPU scheduler (t-017): pure policy plus every handoff/failure path,
with in-memory fakes for ComfyUI, nvidia-smi, Ollama and the TextJob API."""
import sys
import json
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import gpu_scheduler as gs
from gpu_lease import GpuLease
from relay_text_executor import UnsafeEngineState

NOW = datetime(2026, 12, 12, 20, 0, tzinfo=timezone.utc)
POLICY = gs.Policy()


def iso(minutes):
    return (NOW + timedelta(minutes=minutes)).isoformat().replace("+00:00", "Z")


def group(model, pending=1, priority=0, deadline=None, age_min=1):
    return gs.Group("ollama", model, pending, priority,
                    NOW + timedelta(minutes=deadline) if deadline is not None else None,
                    NOW - timedelta(minutes=age_min))


def decide(groups, paused=False, art_paused=False, art_idle=False, since=0, summary=True):
    s = gs.Summary(paused, tuple(groups)) if summary else None
    return gs.decide(s, art_paused=art_paused, art_idle=art_idle,
                     art_jobs_since_text=since, policy=POLICY, now=NOW)


# ------------------------------------------------------------------ policy

def test_no_text_work_never_blocks_art():
    assert decide([]).action == "art"
    assert decide([group("a")], paused=True).action == "art"
    assert decide([], summary=False).action == "art"
    assert decide([], art_paused=True).action == "art"


def test_art_paused_by_owner_holds_text():
    d = decide([group("a", deadline=1)], art_paused=True, art_idle=True)
    assert d.action == "hold"


def test_deadline_escalation_beats_busy_art():
    d = decide([group("slow", age_min=50), group("chat", deadline=2)], art_idle=False)
    assert (d.action, d.model, d.reason) == ("text", "chat", "deadline escalation")
    assert d.max_jobs == POLICY.batch_max_jobs and d.max_s == POLICY.batch_max_s
    far = decide([group("chat", deadline=120)], art_idle=False)
    assert far.action == "art"


def test_art_idle_serves_text_in_deadline_priority_age_order():
    d = decide([group("old", age_min=30), group("hi", priority=9), group("due", deadline=60)],
               art_idle=True)
    assert d.model == "due" and d.reason == "art idle"
    d = decide([group("old", age_min=30), group("hi", priority=9)], art_idle=True)
    assert d.model == "hi"


def test_starvation_needs_art_quantum_first():
    starving = [group("fresh"), group("old", age_min=25)]
    assert decide(starving, since=POLICY.art_quantum_jobs - 1).action == "art"
    d = decide(starving, since=POLICY.art_quantum_jobs)
    assert (d.action, d.model, d.reason) == ("text", "old", "starvation after art quantum")
    assert decide([group("young", age_min=5)], since=99).action == "art"


def test_parse_summary_trusts_only_declared_inventory():
    data = {"paused": False, "total": 3, "groups": [
        {"provider": "ollama", "model": "qwen3:4b", "pending": 2, "maxPriority": 1,
         "earliestDeadlineAt": iso(5), "oldestCreatedAt": iso(-3)},
        {"provider": "ollama", "model": "not-installed", "pending": 1, "maxPriority": 0,
         "earliestDeadlineAt": None, "oldestCreatedAt": iso(-1)},
        {"provider": "comfy", "model": "qwen3:4b", "pending": 1, "maxPriority": 0,
         "earliestDeadlineAt": None, "oldestCreatedAt": iso(-1)}]}
    summary = gs.parse_summary(data, ["qwen3:4b"])
    assert [g.model for g in summary.groups] == ["qwen3:4b"]
    assert summary.groups[0].earliest_deadline == NOW + timedelta(minutes=5)
    for bad in [None, {"paused": "no", "groups": []}, {"paused": False, "groups": {}},
                {"paused": False, "groups": [{"provider": "ollama", "model": "qwen3:4b",
                                              "pending": 0, "maxPriority": 0}]}]:
        with pytest.raises(ValueError):
            gs.parse_summary(bad, ["qwen3:4b"])


def test_env_flag_policy_clamps_and_rollback():
    assert gs.enabled_from_env({}) is False
    assert gs.enabled_from_env({"KR_TEXT_JOBS_ENABLED": "0"}) is False
    assert gs.enabled_from_env({"KR_TEXT_JOBS_ENABLED": "1"}) is True
    p = gs.Policy.from_env({"KR_TEXT_BATCH_MAX_JOBS": "999", "KR_TEXT_POLL_SECONDS": "x",
                            "KR_TEXT_ESCALATE_SECONDS": "1"})
    assert (p.batch_max_jobs, p.poll_s, p.escalate_s) == (50, 1, 30)
    assert gs.build_from_env(agent_id="box", base_url="https://kindrobots.org", token="t",
                             log=print, env={}) is None


# ------------------------------------------------------------------ runner fakes

class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


class Host:
    def __init__(self):
        self.idle, self.paused, self.frees = True, False, 0
        self.memory = [(9000, 3000)]  # (free, used) MiB, last value repeats

    def comfy_idle(self):
        return self.idle

    def comfy_free(self):
        self.frees += 1

    def gpu_memory(self):
        return self.memory.pop(0) if len(self.memory) > 1 else self.memory[0]

    def queue_state(self):
        return {"paused": self.paused}


class Executor:
    def __init__(self):
        self.batch_model = None
        self.resident = []
        self.events = []
        self.fail_end = False
        self.fail_unload = False

    def installed(self):
        return ["qwen3:4b", "qwen3:8b"]

    def begin_batch(self, model):
        if self.resident:
            raise UnsafeEngineState("Ollama was not empty before admission")
        self.batch_model = model
        self.events.append(("begin", model))

    def prewarm(self, keep_alive_s=120):
        self.resident = [self.batch_model]
        self.events.append(("prewarm", self.batch_model))

    def end_batch(self):
        model, self.batch_model = self.batch_model, None
        self.events.append(("end", model))
        if self.fail_end:
            self.resident = [model]
            raise UnsafeEngineState("Ollama release not verified")
        self.resident = []

    def resident_names(self):
        return list(self.resident)

    def unload_all(self):
        self.events.append(("unload_all",))
        if self.fail_unload:
            raise UnsafeEngineState("Ollama release not verified")
        self.resident = []

    def __call__(self, job, checkpoint):
        assert self.batch_model == job["model"]
        self.resident = [job["model"]]
        self.events.append(("run", job["id"]))
        return {"provider": "ollama", "model": job["model"], "text": "ok"}


class Api:
    """In-memory /api/text-jobs/worker."""

    def __init__(self, jobs=(), paused=False):
        self.jobs = list(jobs)
        self.paused = paused
        self.calls = []
        self.gpu_reports = []
        self.leases = {}

    def __call__(self, body):
        op = body["operation"]
        self.calls.append(op)
        if op == "summary":
            self.gpu_reports.append(body.get("gpu"))
        if op == "summary":
            groups = {}
            for job in self.jobs:
                if job["model"] in body["models"]:
                    g = groups.setdefault(job["model"], {
                        "provider": "ollama", "model": job["model"], "pending": 0,
                        "maxPriority": -100, "earliestDeadlineAt": None,
                        "oldestCreatedAt": iso(-job.get("age", 1))})
                    g["pending"] += 1
                    g["maxPriority"] = max(g["maxPriority"], job.get("priority", 0))
                    if job.get("deadline") is not None:
                        g["earliestDeadlineAt"] = iso(job["deadline"])
            return 200, {"success": True, "data": {"paused": self.paused, "total": len(self.jobs),
                                                   "groups": list(groups.values())}}
        if op == "claim":
            for job in self.jobs:
                if job["model"] in body["models"] and not self.paused:
                    self.jobs.remove(job)
                    token = str(uuid.uuid4())
                    self.leases[job["id"]] = token
                    return 200, {"success": True, "data": {"job": {
                        "id": job["id"], "provider": "ollama", "model": job["model"],
                        "request": {}, "leaseToken": token, "deadlineAt": None}}}
            return 200, {"success": True, "data": {"job": None}}
        if op == "heartbeat":
            return 200, {"success": True, "data": {
                "cancelRequested": False, "leaseExpiresAt": iso(5)}}
        if op == "complete":
            return 200, {"success": True, "data": {"id": body["id"], "status": "DONE"}}
        if op == "fail":
            return 200, {"success": True, "data": {"id": body["id"], "status": "PENDING"}}
        raise AssertionError(op)


def make(tmp_path, jobs=(), policy=POLICY, **kw):
    clock = Clock()
    api = Api(jobs, kw.pop("paused", False))
    logs = []
    sched = gs.TextScheduler(
        worker_id="ferngrotto-text", post=api, executor=kw.pop("executor", Executor()),
        host=kw.pop("host", Host()), lease=GpuLease("relay", tmp_path / "gpu.lease"),
        policy=policy, quarantine_path=tmp_path / "gpu.quarantine", log=logs.append,
        clock=clock, sleep=clock.sleep, now=lambda: NOW)
    return sched, api, clock, logs


def jobs(n, model="qwen3:4b", **extra):
    return [{"id": i + 1, "model": model, **extra} for i in range(n)]


# ------------------------------------------------------------------ runner

def test_idle_art_hands_gpu_to_a_bounded_warm_batch(tmp_path):
    sched, api, clock, logs = make(tmp_path, jobs(3))
    sched.art_jobs_since_text = 4
    assert sched.turn(art_idle=True) == "text"
    ex = sched.executor
    assert ex.events == [("unload_all",), ("begin", "qwen3:4b"), ("run", 1), ("run", 2),
                         ("run", 3), ("end", "qwen3:4b")]
    assert sched.host.frees == 1
    assert api.calls.count("complete") == 3
    assert sched.art_jobs_since_text == 0
    assert not sched.lease.held
    assert GpuLease("probe", tmp_path / "gpu.lease").try_acquire("x")  # released to art
    assert any("GPU back to art" in line for line in logs)


def test_batch_respects_job_and_time_bounds(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(5), policy=gs.Policy(batch_max_jobs=2))
    assert sched.turn(art_idle=True) == "text"
    assert [e for e in sched.executor.events if e[0] == "run"] == [("run", 1), ("run", 2)]
    assert len(api.jobs) == 3

    sched, api, clock, _ = make(tmp_path / "t", jobs(5), policy=gs.Policy(batch_max_s=30))

    class Slow(Executor):
        def __call__(self, job, checkpoint):
            clock.t += 20
            return super().__call__(job, checkpoint)
    sched.executor = Slow()
    assert sched.turn(art_idle=True) == "text"
    assert len(api.jobs) == 3  # two 20 s jobs crossed the 30 s bound


def test_affinity_claims_only_the_batch_model(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(1, "qwen3:8b", deadline=1) + [
        {"id": 9, "model": "qwen3:4b"}, {"id": 10, "model": "qwen3:8b"}])
    assert sched.turn(art_idle=False) == "text"
    assert [e for e in sched.executor.events if e[0] == "run"] == [("run", 1), ("run", 10)]
    assert [j["id"] for j in api.jobs] == [9]


def test_busy_art_and_no_due_text_stays_art(tmp_path):
    sched, api, clock, _ = make(tmp_path, jobs(2))
    assert sched.turn(art_idle=False) == "art"
    assert "claim" not in api.calls
    # Throttled: the next boundary inside poll_s does not even read the summary.
    calls = len(api.calls)
    assert sched.turn(art_idle=True) == "art"
    assert len(api.calls) == calls
    clock.t += POLICY.poll_s
    assert sched.turn(art_idle=True) == "text"


def test_paused_lane_and_paused_art(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(2), paused=True)
    assert sched.turn(art_idle=True) == "art"
    assert "claim" not in api.calls
    host = Host()
    host.paused = True
    sched, api, _, logs = make(tmp_path / "b", jobs(2), host=host)
    assert sched.turn(art_idle=True) == "hold"
    assert "claim" not in api.calls and any("art queue paused" in line for line in logs)


def test_other_lease_holder_comfy_busy_or_low_vram_hold_without_claiming(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(2))
    sched.recovered = True
    trainer = GpuLease("trainer", tmp_path / "gpu.lease")
    assert trainer.try_acquire("training")
    assert sched.turn(art_idle=True) == "hold"
    trainer.release()

    host = Host()
    host.idle = False
    sched, api, _, _ = make(tmp_path / "c", jobs(2), host=host)
    assert sched.turn(art_idle=True) == "hold"
    assert "claim" not in api.calls and host.frees == 0

    host = Host()
    host.memory = [(2000, 10000)]
    sched, api, _, _ = make(tmp_path / "v", jobs(2), host=host)
    assert sched.turn(art_idle=True) == "hold"
    assert host.frees == 1 and ("begin", "qwen3:4b") not in sched.executor.events
    assert "claim" not in api.calls


def test_unverified_release_quarantines_art_and_text_until_verified(tmp_path):
    sched, api, clock, logs = make(tmp_path, jobs(2))
    sched.executor.fail_end = True
    assert sched.turn(art_idle=True) == "hold"
    assert sched.quarantined
    assert (tmp_path / "gpu.quarantine").exists()
    with sched.art_lease() as held:
        assert held is False  # art must not resume on an uncertain release
    sched.executor.fail_unload = True
    clock.t += POLICY.recovery_retry_s
    assert sched.turn(art_idle=True) == "hold"
    assert sched.quarantined
    sched.executor.fail_unload = False
    sched.executor.fail_end = False
    clock.t += POLICY.recovery_retry_s
    assert sched.turn(art_idle=True) in ("text", "art")
    assert not sched.quarantined and not (tmp_path / "gpu.quarantine").exists()
    assert any("quarantine cleared" in line for line in logs)


def test_vram_not_recovered_quarantines(tmp_path):
    host = Host()
    host.memory = [(9000, 3000), (3000, 9000)]
    sched, _, _, _ = make(tmp_path, jobs(1), host=host)
    assert sched.turn(art_idle=True) == "hold"
    assert "VRAM did not recover" in sched.quarantined


def test_restart_recovery_reads_marker_and_unloads_leftovers(tmp_path):
    (tmp_path / "gpu.quarantine").write_text('{"reason": "crash mid batch"}')
    ex = Executor()
    ex.resident = ["qwen3:8b"]  # left warm by a crashed relay
    sched, api, _, logs = make(tmp_path, jobs(1), executor=ex)
    assert sched.quarantined == "crash mid batch"
    assert sched.turn(art_idle=True) == "text"
    assert ex.events[0] == ("unload_all",)
    assert not sched.quarantined


def test_startup_unload_failure_quarantines(tmp_path):
    ex = Executor()
    ex.resident = ["qwen3:8b"]
    ex.fail_unload = True
    sched, _, _, _ = make(tmp_path, jobs(1), executor=ex)
    assert sched.turn(art_idle=True) == "hold"
    assert sched.quarantined


def test_summary_failure_or_empty_inventory_keeps_art(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(1))
    sched.post = lambda body: (500, {"success": False})
    assert sched.turn(art_idle=True) == "art"
    sched, _, _, _ = make(tmp_path / "e", jobs(1))
    sched.executor.installed = lambda: []
    assert sched.turn(art_idle=True) == "art"


def test_art_lease_fences_other_consumers(tmp_path):
    sched, _, _, _ = make(tmp_path)
    other = GpuLease("bench", tmp_path / "gpu.lease")
    with sched.art_lease() as held:
        assert held is True
        assert other.try_acquire("window") is False
    assert other.try_acquire("window") is True
    with sched.art_lease() as held:
        assert held is False
    sched.note_art_job()
    assert sched.art_jobs_since_text == 1


def test_summary_polls_carry_gpu_status_for_the_console(tmp_path):
    sched, api, clock, _ = make(tmp_path, jobs(1))
    assert sched.turn(art_idle=True) == "text"
    # First poll reports the startup state, the batch start reports "text".
    assert api.gpu_reports[0] == {"state": "art", "reason": "recovered after verified unload",
                                  "batchModel": None}
    assert api.gpu_reports[1] == {"state": "text", "reason": "art idle", "batchModel": "qwen3:4b"}
    assert sched.gpu["state"] == "art"

    sched.executor.fail_end = True
    api.jobs.extend(jobs(1))
    clock.t += POLICY.poll_s
    assert sched.turn(art_idle=True) == "hold"
    clock.t += POLICY.poll_s
    sched.executor.fail_unload = True
    clock.t += POLICY.recovery_retry_s
    assert sched.turn(art_idle=True) == "hold"
    assert api.gpu_reports[-1]["state"] == "quarantined"
    assert "release not verified" in api.gpu_reports[-1]["reason"]


def test_gpu_report_text_is_printable_and_bounded(tmp_path):
    sched, _, _, _ = make(tmp_path)
    sched._set_gpu("hold", "busy\n\x00" + "x" * 300, 7)
    assert sched.gpu["reason"].startswith("busy") and len(sched.gpu["reason"]) == 160
    assert "\n" not in sched.gpu["reason"] and sched.gpu["batchModel"] is None


def test_dream_tick_enqueues_before_summary_and_uses_existing_text_lane(tmp_path):
    scheduler, api, clock, logs = make(tmp_path)
    ticks = []

    def tick(body):
        ticks.append(body)
        assert scheduler.recovered
        assert api.calls == []
        api.jobs.extend(jobs(1))
        return 200, {"success": True, "data": {"status": "pending"}}

    scheduler.dream_tick = tick
    assert scheduler.turn(True) == "text"
    assert ticks == [{"workerId": "ferngrotto-text",
                      "models": ["qwen3:4b", "qwen3:8b"]}]
    assert api.calls[0] == "summary"
    assert "complete" in api.calls
    assert scheduler.executor.resident == []
    assert scheduler.executor.events.count(("run", 1)) == 1


def test_dream_tick_failure_does_not_stop_art(tmp_path):
    scheduler, api, clock, logs = make(tmp_path)

    def tick(body):
        raise OSError("private error details")

    scheduler.dream_tick = tick
    assert scheduler.turn(False) == "art"
    assert api.calls == ["summary"]
    assert all("private error details" not in line for line in logs)


def test_dream_tick_not_called_without_inventory_or_while_quarantined(tmp_path):
    scheduler, api, clock, logs = make(tmp_path)
    ticks = []
    scheduler.dream_tick = ticks.append
    scheduler.executor.installed = lambda: []
    assert scheduler.turn(True) == "art"
    assert not ticks
    scheduler.executor.fail_unload = True
    scheduler.recovered = False
    scheduler._quarantine("test")
    clock.sleep(100)
    assert scheduler.turn(True) == "hold"
    assert not ticks


def test_interactive_poll_default_and_bounds():
    assert gs.Policy().poll_s == gs.Policy.from_env({}).poll_s == 1
    assert gs.Policy.from_env({"KR_TEXT_POLL_SECONDS": "0"}).poll_s == 1
    assert gs.Policy.from_env({"KR_TEXT_POLL_SECONDS": "5"}).poll_s == 5
    assert gs.Policy.from_env({"KR_TEXT_POLL_SECONDS": "999"}).poll_s == 600


def test_new_job_seen_at_next_second_boundary(tmp_path):
    scheduler, api, clock, _ = make(tmp_path)
    assert scheduler.turn(True) == "art"
    api.jobs.extend(jobs(1, deadline=2))
    clock.t += 0.5
    assert scheduler.turn(True) == "art"
    assert "claim" not in api.calls
    clock.t += 0.5
    assert scheduler.turn(True) == "text"
    assert "complete" in api.calls


def test_fast_summary_does_not_accelerate_dream_reconciliation(tmp_path):
    scheduler, api, clock, _ = make(tmp_path)
    ticks = []
    scheduler.dream_tick = ticks.append
    assert scheduler.turn(True) == "art"
    clock.t += 1
    assert scheduler.turn(True) == "art"
    assert api.calls.count("summary") == 2
    assert len(ticks) == 1
    clock.t += 14
    assert scheduler.turn(True) == "art"
    assert len(ticks) == 2


def test_telemetry_is_independent_of_live_job_lease(tmp_path):
    scheduler, api, _, _ = make(tmp_path)
    sent = []
    scheduler.telemetry_post = lambda body: (sent.append(body) or (200, {"success": True}))
    assert scheduler.report_telemetry()
    assert sent[-1]["operation"] == "telemetry"
    assert sent[-1]["gpu"]["state"] == "hold"
    assert "models" not in sent[-1]
    scheduler.inventory = ["qwen3:4b"]
    scheduler._set_gpu("text", "active batch", "qwen3:4b")
    api.leases[1] = "active-lease"
    assert scheduler.report_telemetry()
    assert sent[-1]["models"] == ["qwen3:4b"]
    assert sent[-1]["gpu"]["batchModel"] == "qwen3:4b"
    assert api.calls == []
    assert api.leases == {1: "active-lease"}


def test_telemetry_failure_does_not_change_scheduler_state(tmp_path):
    scheduler, api, _, _ = make(tmp_path)
    scheduler.telemetry_post = lambda body: (400, {})
    scheduler._set_gpu("quarantined", "release not verified")
    before = dict(scheduler.gpu)
    assert not scheduler.report_telemetry()
    assert scheduler.gpu == before
    assert api.calls == []


def request_conversation(path, instant, model="qwen3:4b", ttl=30_000):
    path.write_text(json.dumps({"version": 1, "model": model,
                                "expiresAtMs": int(instant.timestamp() * 1000) + ttl}),
                    encoding="utf-8")


def test_conversation_request_rejects_expired_future_and_malformed(tmp_path):
    path = tmp_path / "request.json"
    assert gs.conversation_model(path, NOW) is None
    for ttl in (0, -1, 30_001):
        request_conversation(path, NOW, ttl=ttl)
        assert gs.conversation_model(path, NOW) is None
    request_conversation(path, NOW)
    assert gs.conversation_model(path, NOW) == "qwen3:4b"
    path.write_text("not json", encoding="utf-8")
    assert gs.conversation_model(path, NOW) is None


def test_dedicated_window_keeps_model_until_expiry_and_yields_art(tmp_path):
    scheduler, api, clock, _ = make(tmp_path, jobs(1))
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)
    path = tmp_path / "request.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW, ttl=3_000)
    assert scheduler.turn(False) == "text"
    assert clock.t == 1003
    assert api.calls.count("complete") == 1
    assert scheduler.executor.events == [("unload_all",), ("begin", "qwen3:4b"),
                                         ("prewarm", "qwen3:4b"), ("run", 1), ("end", "qwen3:4b")]
    assert scheduler.executor.resident == []
    assert not scheduler.lease.held
    assert scheduler.turn(False) == "art"


def test_dedicated_window_honors_pause_and_inventory(tmp_path):
    scheduler, api, _, _ = make(tmp_path, paused=True)
    path = tmp_path / "request.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW)
    assert scheduler.turn(False) == "art"
    assert "claim" not in api.calls
    scheduler, api, _, _ = make(tmp_path)
    scheduler.conversation_request = path
    request_conversation(path, NOW, model="missing")
    assert scheduler.turn(False) == "art"
    assert "claim" not in api.calls


def test_dedicated_release_failure_quarantines(tmp_path):
    scheduler, api, clock, _ = make(tmp_path, jobs(1))
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)
    path = tmp_path / "request.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW, ttl=1_000)
    scheduler.executor.fail_end = True
    assert scheduler.turn(False) == "hold"
    assert scheduler.quarantined
    with scheduler.art_lease() as held:
        assert not held

def test_high_priority_text_does_not_need_deadline(tmp_path):
    assert decide([group("chat", priority=80), group("bulk")]).reason == "interactive priority"
    assert decide([group("bulk", priority=79)]).action == "art"


def test_predictive_preload_without_claim_and_expiry(tmp_path):
    scheduler, api, clock, _ = make(tmp_path)
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)
    path = tmp_path / "request.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW, ttl=3_000)
    assert scheduler.turn(False) == "text"
    assert ("prewarm", "qwen3:4b") in scheduler.executor.events
    assert "complete" not in api.calls
    assert not scheduler.executor.resident
    assert not scheduler.lease.held


def test_prewarm_error_releases_without_claim(tmp_path):
    class FailedWarm(Executor):
        def prewarm(self, keep_alive_s=120):
            super().prewarm(keep_alive_s)
            raise ValueError("load failed")

    scheduler, api, clock, _ = make(tmp_path, jobs(1), executor=FailedWarm())
    path = tmp_path / "request.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW)
    assert scheduler.turn(False) == "text"
    assert "claim" not in api.calls
    assert not scheduler.executor.resident
    assert not scheduler.lease.held


def test_conversation_warm_window_config_bounds():
    assert gs.Policy.from_env({"KR_TEXT_CONVERSATION_WARM_SECONDS": "9999"}).conversation_max_s == 900
    assert gs.Policy.from_env({"KR_TEXT_CONVERSATION_WARM_SECONDS": "1"}).conversation_max_s == 15

def test_server_hint_is_validated_and_warms_without_local_file(tmp_path):
    scheduler, api, clock, _ = make(tmp_path)
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)
    expiry = (NOW + timedelta(seconds=3)).isoformat()

    def post(body):
        status, result = api(body)
        if body["operation"] == "summary":
            result["data"]["conversation"] = {"model": "qwen3:4b", "expiresAt": expiry}
        return status, result

    scheduler.post = post
    assert scheduler.turn(False) == "text"
    assert ("prewarm", "qwen3:4b") in scheduler.executor.events
    assert clock.t == 1003
    assert not scheduler.lease.held
    assert "complete" not in api.calls


def test_server_hint_ends_on_disconnect_before_next_claim(tmp_path):
    scheduler, api, clock, _ = make(tmp_path, jobs(1))
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)

    def post(body):
        status, result = api(body)
        if body["operation"] == "summary" and "complete" not in api.calls:
            result["data"]["conversation"] = {
                "model": "qwen3:4b", "expiresAt": (NOW + timedelta(seconds=45)).isoformat()}
        return status, result

    scheduler.post = post
    assert scheduler.turn(False) == "text"
    assert api.calls.count("claim") == 1
    assert api.calls.count("complete") == 1
    assert scheduler.requested_conversation() is None
    assert not scheduler.lease.held


def test_server_hint_rejects_uninstalled_malformed_expired_or_future(tmp_path):
    for model, expiry in (("unknown", NOW.isoformat()), ("qwen3:4b", "bad"),
                          ("qwen3:4b", NOW.isoformat()),
                          ("qwen3:4b", (NOW + timedelta(seconds=46)).isoformat())):
        scheduler, api, _, _ = make(tmp_path)
        def post(body):
            status, result = api(body)
            if body["operation"] == "summary":
                result["data"]["conversation"] = {"model": model, "expiresAt": expiry}
            return status, result
        scheduler.post = post
        assert scheduler.turn(False) == "art"
        assert not any(event[0] == "prewarm" for event in scheduler.executor.events)


def test_local_request_wins_conflicting_server_hint(tmp_path):
    scheduler, api, _, _ = make(tmp_path)
    path = tmp_path / "intent.json"
    scheduler.conversation_request = path
    request_conversation(path, NOW, model="qwen3:8b")
    scheduler.inventory = ["qwen3:4b", "qwen3:8b"]
    scheduler.server_conversation = ("qwen3:4b", NOW + timedelta(seconds=45))
    assert scheduler.requested_conversation() == "qwen3:8b"


def test_server_hint_renews_across_cold_preload(tmp_path):
    scheduler, api, clock, _ = make(tmp_path, jobs(1))
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)

    class ColdExecutor(Executor):
        def prewarm(self, keep_alive_s=120):
            super().prewarm(keep_alive_s)
            clock.t += 50

    scheduler.executor = ColdExecutor()

    def post(body):
        status, result = api(body)
        if body["operation"] == "summary" and "complete" not in api.calls:
            result["data"]["conversation"] = {
                "model": "qwen3:4b",
                "expiresAt": (scheduler.now() + timedelta(seconds=30)).isoformat(),
            }
        return status, result

    scheduler.post = post
    assert scheduler.turn(False) == "text"
    assert api.calls.count("complete") == 1
    assert not scheduler.lease.held


def call_scheduler(tmp_path, *, call_s, arrivals=(), policy=POLICY, local=False):
    """A scheduler whose site reports a live call for `call_s` seconds, with
    one turn arriving at each offset in `arrivals`."""
    scheduler, api, clock, logs = make(tmp_path, policy=policy)
    scheduler.now = lambda: NOW + timedelta(seconds=clock.t - 1000)
    waiting = list(enumerate(arrivals, start=1))
    path = tmp_path / "intent.json"
    if local:
        scheduler.conversation_request = path

    def post(body):
        elapsed = clock.t - 1000
        while waiting and waiting[0][1] <= elapsed:
            api.jobs.append({"id": waiting.pop(0)[0], "model": "qwen3:4b", "priority": 100})
        status, result = api(body)
        if body["operation"] == "heartbeat":
            result["data"]["leaseExpiresAt"] = (scheduler.now() + timedelta(minutes=5)).isoformat()
        if body["operation"] == "summary" and elapsed < call_s:
            if local:
                request_conversation(path, scheduler.now())
            else:
                result["data"]["conversation"] = {
                    "model": "qwen3:4b",
                    "expiresAt": (scheduler.now() + timedelta(seconds=40)).isoformat()}
        elif local:
            path.unlink(missing_ok=True)
        return status, result

    if local:
        request_conversation(path, NOW)
    scheduler.post = post
    return scheduler, api, clock, logs


def loads(scheduler):
    events = [event[0] for event in scheduler.executor.events]
    return events.count("begin"), events.count("end")


def test_live_call_keeps_one_model_past_the_window_and_job_limits(tmp_path):
    turns = range(5, 600, 20)
    assert len(turns) > POLICY.batch_max_jobs and 600 > POLICY.conversation_max_s
    scheduler, api, clock, _ = call_scheduler(tmp_path, call_s=600, arrivals=turns)
    assert scheduler.turn(False) == "text"
    assert loads(scheduler) == (1, 1)
    assert api.calls.count("complete") == len(turns)
    assert clock.t == 1600  # hung up: the GPU goes back at the next check
    assert not scheduler.executor.resident
    assert not scheduler.lease.held


def test_quiet_call_renews_the_short_keep_alive(tmp_path):
    scheduler, _, clock, _ = call_scheduler(tmp_path, call_s=170)
    kept = []
    original = scheduler.executor.prewarm

    def prewarm(keep_alive_s=120):
        kept.append((clock.t, keep_alive_s))
        original(keep_alive_s)

    scheduler.executor.prewarm = prewarm
    assert scheduler.turn(False) == "text"
    assert loads(scheduler) == (1, 1)
    assert {ttl for _, ttl in kept} == {POLICY.conversation_max_s}
    gaps = [b[0] - a[0] for a, b in zip(kept, kept[1:])]
    assert len(kept) > 2 and max(gaps) < POLICY.conversation_max_s / 2
    assert 1170 - kept[-1][0] < POLICY.conversation_max_s / 2


def test_call_residency_has_a_ceiling_then_yields_art(tmp_path):
    policy = gs.Policy(call_max_s=300)
    scheduler, _, clock, _ = call_scheduler(tmp_path, call_s=10_000, policy=policy)
    assert scheduler.turn(False) == "text"
    assert clock.t == 1300
    assert loads(scheduler) == (1, 1)
    assert not scheduler.lease.held
    assert scheduler.turn(False) == "art"


def test_local_window_keeps_its_short_bound(tmp_path):
    scheduler, _, clock, _ = call_scheduler(tmp_path, call_s=10_000, local=True)
    assert scheduler.turn(False) == "text"
    assert clock.t == 1000 + POLICY.conversation_max_s
    assert not scheduler.lease.held


def test_reply_longer_than_the_hint_does_not_end_the_call_window(tmp_path):
    scheduler, api, clock, _ = call_scheduler(tmp_path, call_s=300, arrivals=(80, 150))

    class Slow(Executor):
        def __call__(self, job, checkpoint):
            clock.t += 60
            return super().__call__(job, checkpoint)

    scheduler.executor = Slow()
    assert scheduler.turn(False) == "text"
    assert loads(scheduler) == (1, 1)
    assert api.calls.count("complete") == 2


def test_call_warm_ceiling_config_bounds():
    assert gs.Policy().call_max_s == 1800
    assert gs.Policy.from_env({"KR_TEXT_CALL_WARM_MAX_SECONDS": "99999"}).call_max_s == 7200
    assert gs.Policy.from_env({"KR_TEXT_CALL_WARM_MAX_SECONDS": "1"}).call_max_s == 15


# ------------------------------------------------- chat never waits behind other text

def test_waiting_chat_goes_before_background_text_that_is_due():
    chat = group("chat", priority=100, deadline=40)
    due = group("digest", deadline=5)
    assert decide([due, chat]).model == "chat"
    assert decide([due]).reason == "deadline escalation"
    spoken = group("call", priority=100, deadline=2)
    assert decide([chat, spoken]).model == "call"


def test_background_batch_steps_aside_for_chat_on_another_model(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(5, "qwen3:4b"))

    class ChatArrives(Executor):
        def __call__(self, job, checkpoint):
            if job["id"] == 2:
                api.jobs.append({"id": 50, "model": "qwen3:8b", "priority": 100})
            return super().__call__(job, checkpoint)

    sched.executor = ChatArrives()
    assert sched.turn(art_idle=True) == "text"
    assert [e[1] for e in sched.executor.events if e[0] == "run"] == [1, 2]
    sched.next_poll = 0
    assert sched.turn(art_idle=False) == "text"
    assert [e[1] for e in sched.executor.events if e[0] == "run"] == [1, 2, 50]


def test_batch_check_failure_does_not_end_the_batch(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(3))
    summaries = []

    def post(body):
        if body["operation"] == "summary":
            summaries.append(1)
            if len(summaries) > 2:
                raise OSError("site restarting")
        return api(body)

    sched.post = post
    assert sched.turn(art_idle=True) == "text"
    assert api.calls.count("complete") == 3


def test_one_missed_model_list_does_not_give_the_boundary_to_a_long_picture(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(1, priority=100))
    real, answers = sched.executor.installed, [TimeoutError(), None]

    def installed():
        problem = answers.pop(0) if answers else None
        if problem:
            raise problem
        return real()

    sched.executor.installed = installed
    assert sched.turn(art_idle=False) == "text"


def test_one_missed_summary_does_not_give_the_boundary_to_a_long_picture(tmp_path):
    sched, api, _, _ = make(tmp_path, jobs(1, priority=100))
    failures = [1]

    def post(body):
        if body["operation"] == "summary" and failures:
            failures.pop()
            raise OSError("site restarting")
        return api(body)

    sched.post = post
    assert sched.turn(art_idle=False) == "text"


def test_site_restart_during_a_call_keeps_the_model_loaded(tmp_path):
    scheduler, api, clock, _ = call_scheduler(tmp_path, call_s=200, arrivals=(5, 160))
    inner = scheduler.post

    def post(body):
        if 120 <= clock.t - 1000 < 140:
            raise OSError("site restarting")
        return inner(body)

    scheduler.post = post
    assert scheduler.turn(False) == "text"
    assert loads(scheduler) == (1, 1)
    assert api.calls.count("complete") == 2


def test_site_gone_during_a_call_still_gives_the_gpu_back(tmp_path):
    scheduler, api, clock, _ = call_scheduler(tmp_path, call_s=10_000)
    inner = scheduler.post

    def post(body):
        if clock.t - 1000 >= 40:
            raise OSError("site gone")
        return inner(body)

    scheduler.post = post
    assert scheduler.turn(False) == "text"
    assert clock.t - 1000 <= 40 + gs.SERVER_CONVERSATION_TTL_S + 1
    assert not scheduler.executor.resident and not scheduler.lease.held
