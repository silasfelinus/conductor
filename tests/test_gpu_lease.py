"""Host-wide GPU lease (t-017): exclusive across processes, freed on death."""
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

HOME_SERVER = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME_SERVER))
from gpu_lease import GpuLease, default_lease_path


def holder_process(path, hold_until):
    """A child that takes the lease and then waits for a file to appear."""
    code = textwrap.dedent(f"""
        import sys, time, pathlib
        sys.path.insert(0, {str(HOME_SERVER)!r})
        from gpu_lease import GpuLease
        lease = GpuLease("child")
        lease.path = pathlib.Path({str(path)!r})
        lease.sidecar = lease.path.with_name(lease.path.name + ".owner.json")
        assert lease.try_acquire("child work")
        print("held", flush=True)
        while not pathlib.Path({str(hold_until)!r}).exists():
            time.sleep(0.05)
    """)
    proc = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, text=True)
    assert proc.stdout.readline().strip() == "held"
    return proc


def test_exclusive_across_processes_and_freed_on_exit(tmp_path):
    path = tmp_path / "gpu.lease"
    stop = tmp_path / "stop"
    proc = holder_process(path, stop)
    try:
        lease = GpuLease("relay", path)
        assert lease.try_acquire("art job") is False
        assert lease.holder()["owner"] == "child"
        assert lease.holder()["purpose"] == "child work"
    finally:
        stop.touch()
        proc.wait(timeout=10)
    assert lease.try_acquire("art job") is True
    assert lease.holder()["owner"] == "relay"
    lease.release()
    assert lease.holder() is None


def test_killed_holder_never_needs_stealing(tmp_path):
    path = tmp_path / "gpu.lease"
    proc = holder_process(path, tmp_path / "never")
    proc.kill()
    proc.wait(timeout=10)
    lease = GpuLease("trainer", path)
    # The stale sidecar may remain; the OS lock is the truth.
    assert lease.try_acquire("training") is True
    lease.release()


def test_same_process_second_holder_is_refused(tmp_path):
    path = tmp_path / "gpu.lease"
    first, second = GpuLease("a", path), GpuLease("b", path)
    with first.hold("one") as got:
        assert got is True
        with second.hold("two") as other:
            assert other is False
    with second.hold("two") as other:
        assert other is True


def test_acquire_polls_until_deadline_or_stop(tmp_path):
    path = tmp_path / "gpu.lease"
    held = GpuLease("a", path)
    assert held.try_acquire("x")
    ticks = iter(range(100))
    waiter = GpuLease("b", path, clock=lambda: next(ticks), sleep=lambda s: None)
    assert waiter.acquire("y", timeout_s=5) is False
    assert waiter.acquire("y", timeout_s=50, should_stop=lambda: True) is False
    held.release()
    assert waiter.acquire("y", timeout_s=5) is True
    with pytest.raises(RuntimeError):
        waiter.try_acquire("again")
    waiter.release()


def test_lease_path_env_and_owner_validation(tmp_path, monkeypatch):
    monkeypatch.setenv("KR_GPU_LEASE_FILE", str(tmp_path / "custom.lease"))
    assert default_lease_path() == tmp_path / "custom.lease"
    monkeypatch.delenv("KR_GPU_LEASE_FILE")
    assert default_lease_path().name == "gpu.lease"
    with pytest.raises(ValueError):
        GpuLease("  ")

def test_mesh_reservation_survives_process_death(tmp_path):
    path = tmp_path / "gpu.lease"
    code = textwrap.dedent(f"""
        import sys
        sys.path.insert(0, {str(HOME_SERVER)!r})
        from gpu_lease import GpuLease
        lease = GpuLease("relay", {str(path)!r})
        assert lease.try_acquire("mesh")
        lease.reserve_mesh("artjob-4-attempt-1")
        print("held", flush=True)
        import time
        time.sleep(120)
    """)
    proc = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE,
                            text=True)
    try:
        assert proc.stdout.readline().strip() == "held"
    finally:
        proc.kill()
        proc.wait(timeout=10)
    trainer = GpuLease("trainer", path)
    relay = GpuLease("relay", path)
    assert not trainer.try_acquire("training")
    assert not trainer.try_acquire("recovery", mesh_recovery="artjob-4-attempt-1")
    assert not relay.try_acquire("ordinary art")
    assert not relay.try_acquire("recovery", mesh_recovery="artjob-4-attempt-2")
    with relay.hold("recovery", mesh_recovery="artjob-4-attempt-1") as held:
        assert held
        relay.reserve_mesh("artjob-4-attempt-1")
        with pytest.raises(RuntimeError):
            relay.clear_mesh_reservation("artjob-4-attempt-1", reconciled=False)
        with pytest.raises(RuntimeError):
            relay.reserve_mesh("artjob-5-attempt-1")
        relay.clear_mesh_reservation("artjob-4-attempt-1", reconciled=True)
    with trainer.hold("training") as held:
        assert held


def test_mesh_reservation_requires_actual_lease_and_exact_identity(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    with pytest.raises(RuntimeError):
        lease.reserve_mesh("artjob-1-attempt-1")
    assert not lease.try_acquire("recovery", mesh_recovery="artjob-1-attempt-1")
    with lease.hold("art") as held:
        assert held
        with pytest.raises(ValueError):
            lease.reserve_mesh("../unsafe")
        lease.reserve_mesh("artjob-1-attempt-1")
        with pytest.raises(RuntimeError):
            lease.clear_mesh_reservation("artjob-1-attempt-2", reconciled=True)
    assert lease.mesh_reservation()["attemptId"] == "artjob-1-attempt-1"
    assert not lease.held


def test_corrupt_mesh_reservation_fails_closed_without_leaking_os_lock(tmp_path):
    lease = GpuLease("relay", tmp_path / "gpu.lease")
    lease.mesh_reservation_path.write_text("{", encoding="utf-8")
    assert not lease.try_acquire("art")
    assert not lease.try_acquire("recovery", mesh_recovery="artjob-1-attempt-1")
    with pytest.raises(ValueError):
        lease.mesh_reservation()
    # Fixture cleanup only; production never automatically removes a corrupt guard.
    lease.mesh_reservation_path.unlink()
    with lease.hold("art") as held:
        assert held
