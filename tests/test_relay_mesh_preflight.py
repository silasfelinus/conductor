"""Synthetic readiness checks; no real Blender, Comfy or server."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_mesh_preflight import NODE_PROBE, preflight
from relay_subprocess import background_creation_flags
from gpu_lease import GpuLease


def test_preflight_redacts_credentials_and_never_enables_live_flags(tmp_path):
    original = {"KR_RELAY_TOKEN": "fixture-secret", "KR_GPU_LEASE_FILE": str(tmp_path / "lease"),
                "KR_MESH_ADMISSION_ENABLED": "0"}
    calls = []

    def build(**kwargs):
        assert kwargs["token"] == "local-preflight-unused"
        assert kwargs["env"]["KR_MESH_ADMISSION_ENABLED"] == "1"
        return SimpleNamespace(admission_enabled=True, validator=SimpleNamespace(executable="blender"),
                               executor=SimpleNamespace(checkout=tmp_path, node="node",
                                                        config={"comfyUrl": "http://127.0.0.1:8188"}))

    def run(args, **kwargs):
        calls.append(args)
        assert "KR_RELAY_TOKEN" not in kwargs["env"]
        assert kwargs["shell"] is False
        assert kwargs["creationflags"] == background_creation_flags()
        return SimpleNamespace(returncode=0, stdout="Blender 5.2.5" if args[0] == "blender" else
                               '{"profile":"mv-turbo","nodes":11}')

    report = preflight(original, build=build, run=run)
    assert report["hostReady"] and not report["serverVerified"] and not report["storageAclVerified"]
    assert not report["admissionChanged"] and original["KR_MESH_ADMISSION_ENABLED"] == "0"
    assert len(calls) == 2
    assert "loadHunyuanSchema('mv-turbo'" in NODE_PROBE
    assert "origin.origin + '/object_info'" not in NODE_PROBE
    assert not (tmp_path / "lease").exists()

    lease = GpuLease("relay", path=tmp_path / "lease")
    with lease.hold("fixture") as held:
        assert held
        lease.reserve_mesh("artjob-12-attempt-2")
    assert not preflight(original, build=build, run=run)["hostReady"]
    assert lease.mesh_reservation()["attemptId"] == "artjob-12-attempt-2"


def test_bad_configuration_does_not_launch_processes():
    def build(**kwargs):
        raise ValueError("private path and token details")
    def run(*args, **kwargs):
        raise AssertionError("must not launch")
    report = preflight({}, build=build, run=run)
    assert not report["hostReady"]
    assert report["checks"] == {"configuration": {"ok": False, "errorType": "ValueError"}}
