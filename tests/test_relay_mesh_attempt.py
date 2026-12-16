"""Synthetic leased dispatch; no ComfyUI, network or production data."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from gpu_lease import GpuLease
from relay_mesh_executor import MeshReconciliationRequired
from relay_mesh_attempt import run_mesh_candidate

PNG = b"\x89PNG\r\n\x1a\nfixture"
JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "payload": {"media": "mesh-3d", "mesh3d": {"schemaVersion": 1,
       "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}
ATTEMPT = "artjob-12-attempt-2"


class Executor:
    def __init__(self, root):
        self.input_root = root
        self.operations = []
        self.poll_statuses = ["pending", "candidate"]
        self.submit_error = False
        self.prompt_id = "prompt-1"

    def invoke(self, operation, job, reference, *, lease_held):
        assert lease_held
        assert job == JOB
        assert (self.input_root / reference).read_bytes() == PNG
        self.operations.append(operation)
        if operation == "submit":
            if self.submit_error:
                raise MeshReconciliationRequired("lost response")
            return {"promptId": self.prompt_id}
        return {"promptId": self.prompt_id,
                "status": self.poll_statuses.pop(0)}


def run(executor, lease, **kwargs):
    args = dict(executor=executor, lease=lease, renew=lambda job: True,
                fetch_reference=lambda job: PNG, sleep=lambda seconds: None)
    args.update(kwargs)
    return run_mesh_candidate(JOB, **args)


def test_candidate_dispatch_holds_existing_lease_and_preserves_reservation(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    renewals = []
    with lease.hold("art") as held:
        assert held
        receipt = run(executor, lease, renew=lambda job: renewals.append(job["id"]) or True)
        assert receipt["status"] == "candidate"
        assert executor.operations == ["submit", "poll", "poll"]
        assert len(renewals) == 5
        assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("trainer", lease.path).try_acquire("training")


def test_dispatch_requires_real_os_lease(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    with pytest.raises(ValueError, match="held GPU lease"):
        run(executor, lease)
    assert not executor.operations


def test_uncertain_submit_preserves_reservation_and_does_not_poll(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    executor.submit_error = True
    with lease.hold("art") as held:
        assert held
        with pytest.raises(MeshReconciliationRequired, match="lost response"):
            run(executor, lease)
    assert executor.operations == ["submit"]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_recovery_rejects_changed_reference_before_executor(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    with lease.hold("art") as held:
        assert held
        run(executor, lease)
    executor.operations.clear()
    with lease.hold("mesh recovery", mesh_recovery=ATTEMPT) as held:
        assert held
        with pytest.raises(MeshReconciliationRequired):
            run(executor, lease, fetch_reference=lambda job: PNG + b"changed")
        assert not executor.operations


def test_server_lease_loss_stops_before_submit(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    with lease.hold("art") as held:
        assert held
        with pytest.raises(MeshReconciliationRequired, match="server lease"):
            run(executor, lease, renew=lambda job: False)
    assert not executor.operations
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_pending_window_never_releases_or_requeues(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    with lease.hold("art") as held:
        assert held
        with pytest.raises(MeshReconciliationRequired, match="polling window"):
            run(executor, lease, poll_limit=1)
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    with lease.hold("mesh recovery", mesh_recovery=ATTEMPT) as held:
        assert held
        assert run(executor, lease)["status"] == "candidate"


def test_staging_runs_under_lease_and_does_not_clear_reservation(tmp_path, monkeypatch):
    import relay_mesh_attempt
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    executor = Executor(tmp_path)
    executor.config = {"outputRoot": str(tmp_path / "comfy-output")}
    stages = []

    def stage(job, candidate, **roots):
        assert lease.held
        assert lease.mesh_reservation()["attemptId"] == ATTEMPT
        assert job == JOB and candidate["status"] == "candidate"
        assert roots["staging_root"] == tmp_path / "stage"
        stages.append(roots)
        return {"status": "staged-candidate"}

    monkeypatch.setattr(relay_mesh_attempt, "stage_mesh_candidate", stage)
    with lease.hold("art") as held:
        assert held
        assert run(executor, lease, staging_root=tmp_path / "stage") == {"status": "staged-candidate"}
        assert len(stages) == 1
        assert lease.mesh_reservation()["attemptId"] == ATTEMPT
