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


def test_completion_retry_after_lost_response_never_regenerates(tmp_path, monkeypatch):
    import json
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    root = tmp_path / "private"
    folder = root / ATTEMPT
    folder.mkdir(parents=True)
    receipt = {"schemaVersion": 1, "status": "private-delivery"}
    (folder / "delivery.json").write_text(json.dumps(receipt), encoding="utf-8")
    server = {"job": JOB}
    calls = []

    def complete(job, digest):
        assert lease.held and len(digest) == 64
        calls.append("complete")
        if len(calls) == 1:
            server["job"] = {**JOB, "status": "DONE"}
            raise ValueError("lost response")
        assert job["status"] == "DONE"
        return True

    transport = SimpleNamespace(agent_id="relay-a",
                                load_job=lambda _, allow_done=False: server["job"],
                                renew=lambda _: True, fetch_reference=lambda _: b"fixture",
                                complete=complete)
    runs = []
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: runs.append(1) or {"status": "staged-candidate"})
    monkeypatch.setattr(recovery, "deliver_validated_mesh", lambda *_a, **_k: receipt)
    runner = recovery.MeshRecovery(object(), transport, tmp_path, root, complete_enabled=True)
    with pytest.raises(ValueError, match="lost response"):
        runner.recover(lease)
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    restarted = recovery.MeshRecovery(object(), transport, tmp_path, root, complete_enabled=True)
    assert restarted.recover(lease) is True
    assert len(runs) == 1 and calls == ["complete", "complete"]
    assert lease.mesh_reservation() is None


def test_fresh_admission_requires_complete_pipeline_and_held_lease(tmp_path):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    transport = SimpleNamespace(agent_id="relay-a")
    with pytest.raises(ValueError, match="admission requires"):
        recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "private",
                              admission_enabled=True)
    runner = recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "private",
                                   validator=object(), complete_enabled=True, admission_enabled=True)
    job = {**JOB, "projectSlug": "holodeck", "attemptFingerprint": "mesh3d:fixture"}
    with pytest.raises(recovery.MeshReconciliationRequired, match="GPU lease absent"):
        runner.reserve_claim(job, lease)
    with lease.hold("art") as held:
        assert held
        with pytest.raises(recovery.MeshReconciliationRequired, match="identity"):
            runner.reserve_claim({**job, "claimedBy": "other"}, lease)
        assert lease.mesh_reservation() is None
        runner.reserve_claim(job, lease)
        assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")


def test_failed_recovery_backs_off_without_clearing_reservation(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    now = [100.0]
    runs = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda _: True, fetch_reference=lambda _: b"fixture")
    runner = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])

    def fail(*_args, **_kwargs):
        runs.append(now[0])
        raise recovery.MeshReconciliationRequired("node failed")

    monkeypatch.setattr(recovery, "run_mesh_candidate", fail)
    with pytest.raises(recovery.MeshReconciliationRequired):
        runner.recover(lease)
    now[0] = 159
    assert runner.recover(lease) is True
    now[0] = 160
    with pytest.raises(recovery.MeshReconciliationRequired):
        runner.recover(lease)
    now[0] = 279
    assert runner.recover(lease) is True
    assert runs == [100, 160]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")
    now[0] = 280
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: {"status": "staged-candidate"})
    assert runner.recover(lease) is True
    assert runner._failure_count == 0


def test_native_exit_opens_circuit_until_relay_restart(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    now = [100.0]
    runs = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda _: True, fetch_reference=lambda _: b"fixture")
    runner = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])

    def fail(*_args, **_kwargs):
        runs.append(now[0])
        raise recovery.MeshNativeExit("node exit=3221226505 (0xc0000409)")

    monkeypatch.setattr(recovery, "run_mesh_candidate", fail)
    with pytest.raises(recovery.MeshReconciliationRequired, match="native circuit open"):
        runner.recover(lease)
    now[0] = 10000
    assert runner.recover(lease) is True
    assert runs == [100]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")
    # Only an explicit new process/recovery instance can try this reservation.
    restarted = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: {"status": "staged-candidate"})
    assert restarted.recover(lease) is True
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_ordinary_failures_exhaust_retry_budget_without_releasing_gpu(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    now = [100.0]
    runs = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda _: True, fetch_reference=lambda _: b"fixture")
    runner = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])

    def fail(*_args, **_kwargs):
        runs.append(now[0])
        raise recovery.MeshReconciliationRequired("category=reference-timeout")

    monkeypatch.setattr(recovery, "run_mesh_candidate", fail)
    for instant in (100, 160):
        now[0] = instant
        with pytest.raises(recovery.MeshReconciliationRequired, match="reference-timeout"):
            runner.recover(lease)
    now[0] = 279  # still inside the second wait
    assert runner.recover(lease) is True
    now[0] = 280
    with pytest.raises(recovery.MeshReconciliationRequired, match="retry budget exhausted"):
        runner.recover(lease)
    now[0] = 10000
    assert runner.recover(lease) is True
    assert runs == [100, 160, 280]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")


def test_reports_retry_and_blocked_without_releasing_reservation(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    now = [100.0]
    stages = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda _: True, fetch_reference=lambda _: b"fixture",
                                report_stage=lambda job, stage: stages.append((job["id"], stage)))
    runner = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])

    def fail(*_args, **kwargs):
        kwargs["report_stage"]("generating")
        raise ValueError("fixture failure")

    monkeypatch.setattr(recovery, "run_mesh_candidate", fail)
    for instant in (100, 160, 280):
        now[0] = instant
        with pytest.raises((ValueError, recovery.MeshReconciliationRequired)):
            runner.recover(lease)
    assert stages == [(12, "generating"), (12, "retrying"), (12, "generating"),
                      (12, "retrying"), (12, "generating"), (12, "blocked")]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    assert not GpuLease("other", lease.path).try_acquire("art")


def test_restart_uses_durable_staging_receipt_before_comfy(tmp_path, monkeypatch):
    import hashlib
    import json
    import struct
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    folder = tmp_path / ATTEMPT
    folder.mkdir()
    data = struct.pack("<4sIIII", b"glTF", 2, 24, 4, 0x4E4F534A) + b"{}  "
    (folder / "model.glb").write_bytes(data)
    receipt = {"schemaVersion": 1, "status": "staged-candidate",
               "approval": "not-reviewed", "jobId": 12, "attempt": 2,
               "referenceArtImageId": 5, "referenceSha256": "a" * 64,
               "profile": "mv-turbo", "seed": 42, "promptId": "prompt-1",
               "geometryOnly": True, "artifact": {"filename": "model.glb",
                   "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}}
    (folder / "receipt.json").write_text(json.dumps(receipt), encoding="utf-8")
    calls = []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB,
                                renew=lambda _: True)
    validator = SimpleNamespace(validate=lambda job, **kw: calls.append("validate"))
    runner = recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "delivery",
                                  validator=validator)
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: pytest.fail("Comfy must not be called"))
    monkeypatch.setattr(recovery, "deliver_validated_mesh",
                        lambda *_a, **_k: calls.append("deliver"))
    assert runner.recover(lease, staged_only=True) is True
    assert calls == ["validate", "deliver"]
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_invalid_staging_receipt_never_falls_back_to_comfy(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    folder = tmp_path / ATTEMPT
    folder.mkdir()
    (folder / "receipt.json").write_text("{}", encoding="utf-8")
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB)
    runner = recovery.MeshRecovery(object(), transport, tmp_path)
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: pytest.fail("Invalid receipt is not a new render"))
    with pytest.raises(ValueError):
        runner.recover(lease)
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def test_pre_gate_recovery_does_not_generate_without_commit_marker(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    transport = SimpleNamespace(agent_id="relay-a",
                                load_job=lambda _: pytest.fail("no committed staging"))
    runner = recovery.MeshRecovery(object(), transport, tmp_path)
    monkeypatch.setattr(recovery, "run_mesh_candidate",
                        lambda *_a, **_k: pytest.fail("pre-gate generation"))
    assert runner.recover(lease, staged_only=True) is False
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT


def _reserved(tmp_path):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    return lease


def test_validator_rejection_fails_the_job_and_frees_the_gpu(tmp_path, monkeypatch):
    from relay_mesh_validation import MeshRejected
    lease = _reserved(tmp_path)
    failures, logged = [], []
    confirmed = [False]

    def fail(job, reason, detail=None):
        failures.append((job["id"], reason, detail))
        return confirmed[0]

    def validate(job, **_kwargs):
        raise MeshRejected("surface-torn")

    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB, renew=lambda _: True,
                                fetch_reference=lambda _: b"fixture", fail=fail,
                                released=lambda *_: False)
    monkeypatch.setattr(recovery, "run_mesh_candidate", lambda *_a, **_k: {"status": "staged-candidate"})
    monkeypatch.setattr(recovery, "deliver_validated_mesh", lambda *_a, **_k: pytest.fail("delivered"))
    runner = recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "private",
                                   validator=SimpleNamespace(validate=validate), log=logged.append)
    # An unconfirmed server record keeps the GPU reserved.
    with pytest.raises(recovery.MeshReconciliationRequired, match="not confirmed"):
        runner.recover(lease)
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    confirmed[0] = True
    runner._retry_at = 0.0
    assert runner.recover(lease) is True
    assert failures == [(12, "surface-torn", None)] * 2
    assert lease.mesh_reservation() is None and "surface-torn" in logged[-1]
    assert runner.recover(lease) is False
    other = GpuLease("other", lease.path)
    assert other.try_acquire("art")
    other.release()


def test_server_terminal_failure_releases_even_with_the_circuit_open(tmp_path, monkeypatch):
    lease = _reserved(tmp_path)
    now = [100.0]
    state = {"released": False, "reads": 0}

    def released(job_id, attempt):
        assert (job_id, attempt) == (12, 2)
        state["reads"] += 1
        return state["released"]

    def boom(*_a, **_k):
        raise recovery.MeshNativeExit("native")

    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB, renew=lambda _: True,
                                fetch_reference=lambda _: b"fixture", released=released)
    monkeypatch.setattr(recovery, "run_mesh_candidate", boom)
    runner = recovery.MeshRecovery(object(), transport, tmp_path, clock=lambda: now[0])
    with pytest.raises(recovery.MeshReconciliationRequired, match="circuit open"):
        runner.recover(lease)
    assert runner.recover(lease) is True and runner.recover(lease) is True
    assert state["reads"] == 2  # one before the attempt, one throttled while blocked
    assert lease.mesh_reservation()["attemptId"] == ATTEMPT
    state["released"] = True
    now[0] = 131
    assert runner.recover(lease) is True
    assert lease.mesh_reservation() is None
    assert runner.recover(lease) is False


def test_size_refusal_reports_and_logs_what_blender_measured(tmp_path, monkeypatch):
    from relay_mesh_validation import MeshRejected
    lease = _reserved(tmp_path)
    failures, logged = [], []
    detail = {"stage": "source", "triangles": 2_345_678, "meshObjects": 1}

    def fail(job, reason, detail=None):
        failures.append((reason, detail))
        return True

    def validate(job, **_kwargs):
        raise MeshRejected("over-budget", detail)

    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _: JOB, renew=lambda _: True,
                                fetch_reference=lambda _: b"fixture", fail=fail,
                                released=lambda *_: False)
    monkeypatch.setattr(recovery, "run_mesh_candidate", lambda *_a, **_k: {"status": "staged-candidate"})
    monkeypatch.setattr(recovery, "deliver_validated_mesh", lambda *_a, **_k: pytest.fail("delivered"))
    runner = recovery.MeshRecovery(object(), transport, tmp_path, tmp_path / "private",
                                   validator=SimpleNamespace(validate=validate), log=logged.append)
    assert runner.recover(lease) is True
    assert failures == [("over-budget", detail)]
    assert lease.mesh_reservation() is None
    assert "source 2345678 triangles in 1 objects" in logged[-1]


def test_missing_mesh_folder_names_only_its_setting(tmp_path):
    env = {"KR_MESH_RECOVERY_ENABLED": "1"}
    for setting in recovery.MESH_DIRECTORY_SETTINGS:
        (tmp_path / setting).mkdir()
        env[setting] = str(tmp_path / setting)
    offline = tmp_path / "offline-share" / "3d-assets"
    env["KR_MESH_PRIVATE_DELIVERY_ROOT"] = str(offline)
    with pytest.raises(recovery.MeshSetupMissing) as error:
        recovery.build_mesh_recovery(base_url="", token="", agent_id="", comfy_url="", env=env)
    assert error.value.setting == "KR_MESH_PRIVATE_DELIVERY_ROOT"
    assert str(offline) not in str(error.value)


def test_unreachable_share_counts_as_a_missing_folder(tmp_path, monkeypatch):
    env = {"KR_MESH_RECOVERY_ENABLED": "1"}
    for setting in recovery.MESH_DIRECTORY_SETTINGS:
        (tmp_path / setting).mkdir()
        env[setting] = str(tmp_path / setting)
    share = str(tmp_path / "KR_MESH_PRIVATE_DELIVERY_ROOT")
    real_resolve = recovery.Path.resolve

    def resolve(self, strict=False):
        if str(self) == share:
            error = OSError(22, "The network name is no longer available")
            error.winerror = 64
            raise error
        return real_resolve(self, strict=strict)

    monkeypatch.setattr(recovery.Path, "resolve", resolve)
    with pytest.raises(recovery.MeshSetupMissing) as error:
        recovery.build_mesh_recovery(base_url="", token="", agent_id="", comfy_url="", env=env)
    assert error.value.detail == "KR_MESH_PRIVATE_DELIVERY_ROOT directory unreachable (WinError 64)"
    assert share not in str(error.value)


def test_headset_copies_are_made_between_jobs_once_each(tmp_path, monkeypatch):
    import json
    root = tmp_path / "private"
    for name in ("artjob-9-attempt-1", "artjob-12-attempt-2", "artjob-30-attempt-1"):
        (root / name).mkdir(parents=True)
        (root / name / "delivery.json").write_text(json.dumps(
            {"schemaVersion": 1, "artifact": {"sha256": name}}), encoding="utf-8")
    (root / "artjob-30-attempt-1" / recovery.RUNTIME_VERSION).mkdir()  # has one already
    (root / "artjob-31-attempt-1").mkdir()  # not delivered
    made, log = [], []

    def prepare(source, sha256, blender, output):
        assert source == root / sha256 / "model.glb" and output == root / sha256 / "runtime-v1"
        assert blender == Path("/blender")
        made.append(sha256)
        if sha256 == "artjob-12-attempt-2":
            raise ValueError("Blender rejected runtime candidate")
        return {"metrics": {"triangles": 9000}}

    monkeypatch.setattr(recovery, "prepare_runtime_copy", prepare)
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    runner = recovery.MeshRecovery(object(), SimpleNamespace(agent_id="relay-a"), tmp_path, root,
                                   SimpleNamespace(executable=Path("/blender")), log=log.append)
    # The pre-gate pass never does it, and an idle turn makes one and leaves the turn free.
    assert runner.recover(lease, staged_only=True) is False and made == []
    assert runner.recover(lease) is False and made == ["artjob-12-attempt-2"]
    for _ in range(3):
        assert runner.recover(lease) is False
    assert made == ["artjob-12-attempt-2", "artjob-9-attempt-1"]
    assert "no headset copy" in log[0] and "9000 triangles" in log[1]


def test_no_headset_copy_without_blender(tmp_path, monkeypatch):
    monkeypatch.setattr(recovery, "prepare_runtime_copy", lambda *_a: pytest.fail("no Blender here"))
    runner = recovery.MeshRecovery(object(), SimpleNamespace(agent_id="relay-a"), tmp_path, tmp_path)
    assert runner.recover(GpuLease("relay-a relay", tmp_path / "gpu.lease")) is False
