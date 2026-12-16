"""relay_agent.main with the t-017 scheduler hook: art-only regression (flag
unset behaves exactly as before) and the scheduler's turn/lease contract."""
import contextlib
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

RELAY_PATH = Path(__file__).resolve().parents[1] / "ops" / "home-server" / "relay_agent.py"


class Stop(Exception):
    pass


@pytest.fixture
def relay(monkeypatch, tmp_path):
    monkeypatch.setenv("KR_GPU_LEASE_FILE", str(tmp_path / "gpu.lease"))
    spec = importlib.util.spec_from_file_location("relay_agent_sched_test", RELAY_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "KR_RELAY_TOKEN", "test-token")
    monkeypatch.setattr(module, "KR_RELAY_USER_ID", "1")
    for name in ("log_build_identity", "install_shutdown_handler",
                 "warm_object_info_async", "start_heartbeat_thread"):
        monkeypatch.setattr(module, name, lambda: None)
    monkeypatch.setattr(module, "share_available", lambda: True)
    monkeypatch.setattr(module, "engine_available", lambda: True)
    module.events = []
    module.sleep_durations = []
    monkeypatch.setattr(module, "log", lambda message: module.events.append(("log", message)))
    return module


def drive(relay, monkeypatch, claims, ticks=8):
    claims = iter(claims)

    def claim_job():
        relay.events.append(("claim",))
        return next(claims, None)

    sleeps = iter(range(ticks))

    def sleep(seconds):
        relay.sleep_durations.append(seconds)
        relay.events.append(("sleep",))
        if next(sleeps, None) is None:
            raise Stop()

    monkeypatch.setattr(relay, "claim_job", claim_job)
    monkeypatch.setattr(relay, "process", lambda job: relay.events.append(("process", job["id"])))
    monkeypatch.setattr(relay.time, "sleep", sleep)
    with pytest.raises(Stop):
        relay.main()
    return [e for e in relay.events if e[0] != "log"]


def test_flag_unset_is_the_art_only_loop(relay, monkeypatch):
    monkeypatch.delenv("KR_TEXT_JOBS_ENABLED", raising=False)
    assert relay.build_text_scheduler() is None
    events = drive(relay, monkeypatch, [{"id": 1}, {"id": 2}, None, {"id": 3}], ticks=2)
    # Back-to-back jobs claim again immediately; an empty claim sleeps.
    assert events[:7] == [("claim",), ("process", 1), ("claim",), ("process", 2),
                          ("claim",), ("sleep",), ("claim",)]
    assert not any("scheduler" in str(e) for e in relay.events)


def test_flag_zero_and_broken_scheduler_fall_back_to_art_only(relay, monkeypatch):
    monkeypatch.setenv("KR_TEXT_JOBS_ENABLED", "0")
    assert relay.build_text_scheduler() is None
    monkeypatch.setenv("KR_TEXT_JOBS_ENABLED", "1")
    import gpu_scheduler

    def boom(**kwargs):
        raise RuntimeError("no ollama")
    monkeypatch.setattr(gpu_scheduler, "build_from_env", boom)
    assert relay.build_text_scheduler() is None
    assert any("art-only" in e[1] for e in relay.events if e[0] == "log")


class FakeScheduler:
    def __init__(self, turns, leases):
        self.turns, self.leases = iter(turns), iter(leases)
        self.idle_seen, self.art_jobs = [], 0
        self.policy = SimpleNamespace(poll_s=1)

    def turn(self, art_idle):
        self.idle_seen.append(art_idle)
        return next(self.turns, "art")

    @contextlib.contextmanager
    def art_lease(self):
        yield next(self.leases, True)

    def note_art_job(self):
        self.art_jobs += 1


def test_scheduler_turns_gate_art_claims(relay, monkeypatch):
    fake = FakeScheduler(["hold", "text", "art", "art", "art"], [False, True, True])
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: fake)
    events = drive(relay, monkeypatch, [{"id": 7}, None], ticks=3)
    # hold -> sleep, no claim; text -> loop at once; art + no lease -> sleep, no
    # claim; art + lease -> claim/process; then an empty claim marks art idle.
    assert events[:5] == [("sleep",), ("sleep",), ("claim",), ("process", 7), ("claim",)]
    assert fake.art_jobs == 1
    assert fake.idle_seen[:5] == [False, False, False, False, False]
    assert fake.idle_seen[5] is True


def test_empty_art_claim_uses_fast_text_poll_interval(relay, monkeypatch):
    monkeypatch.setattr(relay, "POLL_SECONDS", 2)
    fake = FakeScheduler(["hold", "art"], [True])
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: fake)
    drive(relay, monkeypatch, [None], ticks=2)
    assert relay.sleep_durations[:2] == [2, 1]


def test_art_only_idle_keeps_configured_interval(relay, monkeypatch):
    monkeypatch.setattr(relay, "POLL_SECONDS", 2)
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    drive(relay, monkeypatch, [None], ticks=1)
    assert relay.sleep_durations[0] == 2

def test_art_only_respects_existing_mesh_reservation(relay, monkeypatch):
    from gpu_lease import GpuLease
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    lease = GpuLease(f"{relay.AGENT_ID} relay")
    with lease.hold("mesh") as held:
        assert held
        lease.reserve_mesh("artjob-12-attempt-2")
    events = drive(relay, monkeypatch, [{"id": 7}], ticks=1)
    assert not any(event[0] in ("claim", "process") for event in events)



def test_mesh_recovery_turn_precedes_claim(relay, monkeypatch):
    import relay_mesh_recovery
    monkeypatch.setenv("KR_MESH_RECOVERY_ENABLED", "1")
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    calls = []

    def recover(lease):
        calls.append(lease.owner)
        return True

    monkeypatch.setattr(relay_mesh_recovery, "build_mesh_recovery",
                        lambda **kwargs: SimpleNamespace(recover=recover))
    events = drive(relay, monkeypatch, [{"id": 7}], ticks=1)
    assert calls
    assert not any(event[0] in ("claim", "process") for event in events)
