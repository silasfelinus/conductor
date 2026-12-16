"""Reserved-attempt recovery uses the real local lease; no live API or GPU."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import relay_mesh_recovery as recovery
from gpu_lease import GpuLease

JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "claimedBy": "relay-a", "payload": {"media": "mesh-3d", "mesh3d": {
           "schemaVersion": 1, "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}
ATTEMPT = "artjob-12-attempt-2"


def test_exact_attempt_recovered_once_and_guard_retained(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    reads, runs = [], []
    transport = SimpleNamespace(agent_id="relay-a",
                                load_job=lambda job_id: reads.append(job_id) or JOB,
                                renew=lambda job: True, fetch_reference=lambda job: b"fixture")
    runner = recovery.MeshRecovery(object(), transport, tmp_path)
    assert runner.recover(lease) is False
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)

    def run(job, **kwargs):
        assert job == JOB and kwargs["lease"].held
        assert kwargs["staging_root"] == tmp_path
        runs.append(job)
        return {"status": "staged-candidate"}

    monkeypatch.setattr(recovery, "run_mesh_candidate", run)
    assert runner.recover(lease) is True
    assert runner.recover(lease) is True
    assert reads == [12] and len(runs) == 1
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")


def test_wrong_owner_or_attempt_never_invokes_runner(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: {**JOB, "attempts": 3})
    runner = recovery.MeshRecovery(object(), transport, tmp_path)
    monkeypatch.setattr(recovery, "run_mesh_candidate", lambda *_a, **_k: pytest.fail("wrong attempt"))
    assert runner.recover(GpuLease("other", lease.path)) is True
    with pytest.raises(recovery.MeshReconciliationRequired, match="does not match"):
        runner.recover(lease)
    assert not lease.held and lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_default_disabled():
    assert recovery.build_mesh_recovery(base_url="", token="", agent_id="", comfy_url="", env={}) is None


def test_deliver_after_validation_without_regeneration(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    calls = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda job: calls.append("renew") or True,
                                fetch_reference=lambda job: b"fixture")
    runner = recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "private")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)

    def run(job, **kwargs):
        calls.append("generate")
        return {"status": "staged-candidate"}

    def deliver(job, **kwargs):
        assert lease.held
        calls.append("deliver")
        return None if calls.count("deliver") == 1 else {"status": "private-delivery"}

    monkeypatch.setattr(recovery, "run_mesh_candidate", run)
    monkeypatch.setattr(recovery, "deliver_validated_mesh", deliver)
    assert runner.recover(lease) is True and runner.delivered is None
    assert runner.recover(lease) is True
    assert runner.delivered == {"status": "private-delivery"}
    assert calls.count("generate") == 1
    assert calls.count("renew") == 4
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
