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


@pytest.mark.parametrize("closed", ["share_available", "engine_available"])
def test_text_runs_while_an_art_gate_is_closed(relay, monkeypatch, closed):
    """Chat needs neither the model share nor ComfyUI; art still waits."""
    monkeypatch.setattr(relay, closed, lambda: False)
    fake = FakeScheduler(["text", "text", "art", "hold"], [])
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: fake)
    events = drive(relay, monkeypatch, [{"id": 7}], ticks=2)
    assert set(events) == {("sleep",)}  # never a claim
    assert fake.idle_seen[:4] == [True, True, True, True]


def test_closed_art_gate_without_a_scheduler_only_waits(relay, monkeypatch):
    monkeypatch.setattr(relay, "engine_available", lambda: False)
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    assert set(drive(relay, monkeypatch, [{"id": 7}], ticks=1)) == {("sleep",)}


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

    def recover(lease, *, staged_only=False):
        if staged_only:
            return False
        calls.append(lease.owner)
        return True

    monkeypatch.setattr(relay_mesh_recovery, "build_mesh_recovery",
                        lambda **kwargs: SimpleNamespace(recover=recover))
    events = drive(relay, monkeypatch, [{"id": 7}], ticks=1)
    assert calls
    assert not any(event[0] in ("claim", "process") for event in events)


@pytest.mark.parametrize("colour", [None, False, True])
def test_fresh_mesh_claim_routes_only_to_durable_reservation(relay, monkeypatch, colour):
    import relay_mesh_recovery
    from gpu_lease import GpuLease

    monkeypatch.setenv("KR_MESH_RECOVERY_ENABLED", "1")
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    observed = []
    job = {"id": 12, "attempts": 2, "payload": {"media": "mesh-3d"}}

    def reserve(claim, lease):
        assert lease.held and claim == job
        lease.reserve_mesh("artjob-12-attempt-2")
        observed.append("reserved")

    def recover(lease, *, staged_only=False):
        if staged_only:
            return False
        if lease.mesh_reservation() is not None:
            observed.append("recovery")
            raise KeyboardInterrupt()
        return False

    monkeypatch.setattr(relay_mesh_recovery, "build_mesh_recovery",
                        lambda **kw: SimpleNamespace(admission_enabled=True,
                                                     **({} if colour is None else {"colour_ready": colour}),
                                                     reserve_claim=reserve, recover=recover))

    def claim_job(**claims):
        # Only a relay whose colour setup finished says so.
        expected = {"mesh_capable": True, **({"mesh_colour": True} if colour else {})}
        observed.append("claim" if claims == expected else f"claimed with {claims}")
        return job

    monkeypatch.setattr(relay, "claim_job", claim_job)
    monkeypatch.setattr(relay, "process", lambda _: pytest.fail("generic image dispatch"))
    monkeypatch.setattr(relay, "complete_job", lambda *a, **kw: pytest.fail("generic completion"))
    with pytest.raises(KeyboardInterrupt):
        relay.main()
    assert observed == ["claim", "reserved", "recovery"]
    assert GpuLease(f"{relay.AGENT_ID} relay").mesh_reservation()["attemptId"] == "artjob-12-attempt-2"


def test_committed_mesh_recovery_precedes_unavailable_engine_and_share(relay, monkeypatch):
    import relay_mesh_recovery
    monkeypatch.setenv("KR_MESH_RECOVERY_ENABLED", "1")
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    monkeypatch.setattr(relay, "share_available", lambda: pytest.fail("share gate"))
    monkeypatch.setattr(relay, "engine_available", lambda: pytest.fail("engine gate"))
    calls = []

    def recover(lease, *, staged_only=False):
        assert staged_only
        calls.append(lease.owner)
        return True

    monkeypatch.setattr(relay_mesh_recovery, "build_mesh_recovery",
                        lambda **kwargs: SimpleNamespace(recover=recover))
    events = drive(relay, monkeypatch, [{"id": 7}], ticks=1)
    assert calls
    assert not any(event[0] in ("claim", "process") for event in events)


def test_missing_mesh_folder_at_startup_is_retried(relay, monkeypatch):
    import relay_mesh_recovery
    monkeypatch.setenv("KR_MESH_RECOVERY_ENABLED", "1")
    monkeypatch.setattr(relay, "build_text_scheduler", lambda: None)
    monkeypatch.setattr(relay, "MESH_SETUP_RETRY_SECONDS", 0)
    builds = []

    def build(**kwargs):
        builds.append(1)
        if len(builds) == 1:
            raise relay_mesh_recovery.MeshSetupMissing("KR_MESH_PRIVATE_DELIVERY_ROOT")
        return SimpleNamespace(admission_enabled=True, recover=lambda lease, **kw: False)

    monkeypatch.setattr(relay_mesh_recovery, "build_mesh_recovery", build)
    capable = []
    monkeypatch.setattr(relay, "claim_job", lambda *, mesh_capable=False: capable.append(mesh_capable))
    ticks = iter(range(2))

    def sleep(seconds):
        if next(ticks, None) is None:
            raise Stop()

    monkeypatch.setattr(relay.time, "sleep", sleep)
    with pytest.raises(Stop):
        relay.main()
    logs = [e[1] for e in relay.events if e[0] == "log"]
    assert any("KR_MESH_PRIVATE_DELIVERY_ROOT directory not found" in line for line in logs)
    assert any("fresh admission enabled" in line for line in logs)
    assert len(builds) == 2 and capable and capable[-1] is True
