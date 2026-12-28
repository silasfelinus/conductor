"""Coloured meshes: the private engine's life, its outcomes and the plain fallback."""
import hashlib
import json
import subprocess
import sys
import urllib.error
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import relay_mesh_colour_engine as colour
import relay_mesh_executor as mesh
import relay_mesh_recovery as recovery
from gpu_lease import GpuLease
from relay_mesh_staging import stage_mesh_candidate

ATTEMPT = "artjob-12-attempt-1"
JOB = {"id": 12, "attempts": 1, "engine": "COMFY", "status": "RUNNING", "claimedBy": "relay-a",
       "payload": {"media": "mesh-3d", "mesh3d": {
           "schemaVersion": 1, "profile": "trellis2", "referenceArtImageId": 5, "seed": 42}}}
IMAGE = b"\x89PNG\r\n\x1a\nfixture"
REFUSED = urllib.error.URLError(ConnectionRefusedError())


@pytest.fixture
def small_files(monkeypatch):
    files = tuple((folder, name, 4, "ab" * 32) for folder, name, _, _ in colour.MODEL_FILES)
    monkeypatch.setattr(colour, "MODEL_FILES", files)
    return files


def engine(tmp_path, files, *, windows=False, up=True):
    root = tmp_path / "colour"
    home = tmp_path / "comfy"
    for folder, name, _, _ in files:
        (root / "models" / folder).mkdir(parents=True, exist_ok=True)
        (root / "models" / folder / name).write_bytes(b"1234")
    (root / colour.READY).write_text(json.dumps(
        {"schemaVersion": 1, "sha256": {name: digest for _, name, _, digest in files}}))
    home.mkdir()
    (home / "main.py").write_text("")
    python = tmp_path / "python"
    python.write_text("")
    state = SimpleNamespace(up=False, calls=[], started=[], ran=[], code=None, stdout="")

    def request(url, body=None, timeout=10):
        state.calls.append((url, body))
        if url.startswith("http://127.0.0.1:8188"):
            return None
        if not state.up:
            raise REFUSED
        return {colour.SENTINEL_NODE: {}}

    def popen(args, **kwargs):
        state.started.append((args, kwargs))
        state.up = up
        return SimpleNamespace(pid=77, poll=lambda: state.code, terminate=lambda: setattr(state, "up", False),
                               wait=lambda _timeout: 0, kill=lambda: None)

    def run(args, **_kwargs):
        state.ran.append(args)
        return subprocess.CompletedProcess(args, 0, state.stdout, "")

    ticks = iter(range(0, 10**6, 50))
    made = colour.ColourEngine(root=root, comfy_dir=home, python=python, input_root="in", output_root="out",
                               art_url="http://127.0.0.1:8188", run=run, popen=popen, request=request,
                               clock=lambda: next(ticks), sleep=lambda _s: None, windows=windows)
    return made, state


def test_engine_frees_the_art_model_starts_once_and_carries_no_token(tmp_path, small_files, monkeypatch):
    monkeypatch.setenv("KR_RELAY_TOKEN", "test-only")
    made, state = engine(tmp_path, small_files)
    made.start()
    made.start()
    assert ("http://127.0.0.1:8188/free", {"unload_models": True, "free_memory": True}) in state.calls
    assert len(state.started) == 1
    args, kwargs = state.started[0]
    assert "--disable-all-custom-nodes" in args and args[args.index("--port") + 1] == "8191"
    assert "--disable-metadata" in args
    assert args[args.index("--whitelist-custom-nodes") + 1] == "holodeck_outer_shell.py"
    assert (made.root / "custom_nodes" / "holodeck_outer_shell.py").is_file()
    assert "KR_RELAY_TOKEN" not in kwargs["env"]
    assert made.running()
    made.stop()
    assert not made.running()


def test_a_short_or_unverified_file_means_no_colour(tmp_path, small_files):
    made, _ = engine(tmp_path, small_files)
    assert made.available()
    _, name, _, _ = small_files[0]
    whole = made.root / "models" / small_files[0][0] / name
    whole.write_bytes(b"123")
    assert not made.available()
    whole.write_bytes(b"1234")
    (made.root / colour.READY).unlink()
    assert not made.available()
    with pytest.raises(colour.ColourEngineError):
        made.start()


def test_engine_that_never_answers_is_stopped(tmp_path, small_files):
    made, state = engine(tmp_path, small_files, up=False)
    with pytest.raises(colour.ColourEngineError, match="in time"):
        made.start()
    assert made.process is None and len(state.started) == 1


def test_slow_is_not_gone(tmp_path, small_files):
    made, _ = engine(tmp_path, small_files)
    assert not made.running()
    made.request = lambda *_a, **_k: (_ for _ in ()).throw(TimeoutError())
    assert made.running()


def test_windows_stop_kills_the_tree_and_a_leftover_only_when_it_is_ours(tmp_path, small_files):
    made, state = engine(tmp_path, small_files, windows=True)
    made.start()
    made.stop()
    assert state.ran[-1][:5] == ["taskkill", "/F", "/T", "/PID", "77"]
    state.ran.clear()
    state.stdout = "4242|python.exe main.py --port 8191 --base-directory C:/someone-else"
    made.stop()
    assert [args[0] for args in state.ran] == ["powershell"]
    state.stdout = f"4242|python.exe -s main.py --listen 127.0.0.1 --port 8191 --base-directory {made.root}"
    made.stop()
    assert state.ran[-1][:5] == ["taskkill", "/F", "/T", "/PID", "4242"]


def executor(tmp_path, fake_engine, run):
    roots = {}
    for name in ("checkout", "input", "journal", "output"):
        roots[name] = tmp_path / name
        roots[name].mkdir()
    (roots["checkout"] / "tools").mkdir()
    (roots["checkout"] / "tools" / "mesh-executor.mjs").write_text("// fixture")
    made = mesh.MeshExecutor(checkout=roots["checkout"], input_root=roots["input"], journal_root=roots["journal"],
                             output_root=roots["output"], comfy_url="http://127.0.0.1:8188", run=run,
                             colour_engine=fake_engine)
    return made, mesh.stage_reference(JOB, art_image_id=5, raw=IMAGE, input_root=roots["input"])


class FakeEngine:
    url = "http://127.0.0.1:8191"

    def __init__(self, up=True):
        self.up, self.starts, self.stops = up, 0, 0

    def available(self):
        return True

    def running(self):
        return self.up

    def start(self):
        self.starts += 1

    def stop(self):
        self.stops += 1


def test_colour_prompt_goes_to_the_private_engine_and_is_never_resubmitted(tmp_path):
    packets = []

    def run(argv, **kwargs):
        packets.append(json.loads(kwargs["input"]))
        plan = {**packets[-1]["request"], "outputKind": "textured"}
        return subprocess.CompletedProcess(argv, 0, json.dumps({"schemaVersion": 1, "promptId": "p", "plan": plan}), "")

    fake = FakeEngine()
    made, reference = executor(tmp_path, fake, run)
    made.invoke("submit", JOB, reference, lease_held=True)
    assert fake.starts == 1 and packets[0]["config"]["comfyUrl"] == fake.url
    (tmp_path / "journal" / f"{ATTEMPT}.prompt.json").write_text("{}")
    made.invoke("submit", JOB, reference, lease_held=True)
    assert fake.starts == 1
    fake.up = False
    with pytest.raises(mesh.MeshGenerationFailed, match="stopped during"):
        made.invoke("poll", JOB, reference, lease_held=True)
    made.finish(JOB)
    assert fake.stops == 1


def test_colour_is_offered_only_with_a_holodeck_copy_that_knows_it(tmp_path):
    made, _ = executor(tmp_path, FakeEngine(), None)
    assert not made.colour_ready()
    (made.checkout / "tools" / "trellis-workflow.mjs").write_text("// fixture")
    assert made.colour_ready()
    made.colour_engine = None
    assert not made.colour_ready()


def test_comfy_error_is_a_final_outcome(tmp_path):
    made, reference = executor(tmp_path, FakeEngine(), lambda argv, **_k: subprocess.CompletedProcess(
        argv, 1, "", "MESH_ERROR:generation-failed\n"))
    with pytest.raises(mesh.MeshGenerationFailed):
        made.invoke("submit", JOB, reference, lease_held=True)


def candidate(**changes):
    return {"schemaVersion": 1, "jobId": ATTEMPT, "status": "candidate", "geometryOnly": False,
            "approval": "not-reviewed", "profile": "trellis2", "seed": 42, "promptId": "p", **changes}


def test_plain_shape_is_kept_for_colour_jobs_and_colour_refused_for_plain_ones(tmp_path):
    made, reference = executor(tmp_path, FakeEngine(), None)
    staging = tmp_path / "staging"
    staging.mkdir()
    data = b"glTF\x02\x00\x00\x00" + (24).to_bytes(4, "little") + b"\0" * 12
    folder = tmp_path / "output" / "holodeck" / "benchmark" / ATTEMPT
    folder.mkdir(parents=True)
    (folder / "shape_00001_.glb").write_bytes(data)
    inspection = {"schemaVersion": 1, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
    plain = candidate(geometryOnly=True, reference=reference, inspection=inspection,
                      output=f"holodeck/benchmark/{ATTEMPT}/shape_00001_.glb")
    roots = {"input_root": tmp_path / "input", "output_root": tmp_path / "output", "staging_root": staging}
    assert stage_mesh_candidate(JOB, plain, **roots)["geometryOnly"] is True
    other = {**JOB, "payload": {**JOB["payload"], "mesh3d": {**JOB["payload"]["mesh3d"], "profile": "v2.1"}}}
    with pytest.raises(ValueError, match="does not match"):
        stage_mesh_candidate(other, {**plain, "profile": "v2.1", "geometryOnly": False}, **roots)


def test_failed_generation_is_reported_and_frees_the_gpu(tmp_path, monkeypatch):
    lease = GpuLease("relay-a relay", tmp_path / "gpu.lease")
    with lease.hold("art") as held:
        assert held
        lease.reserve_mesh(ATTEMPT)
    failed, stopped, lines = [], [], []
    transport = SimpleNamespace(agent_id="relay-a", load_job=lambda _id: JOB, renew=lambda _job: True,
                                fetch_reference=lambda _job: IMAGE,
                                fail=lambda job, reason: failed.append((job["id"], reason)) or True)
    runner = recovery.MeshRecovery(SimpleNamespace(finish=stopped.append), transport, tmp_path, log=lines.append)

    def broken(_job, **_kwargs):
        raise mesh.MeshGenerationFailed("Colour engine stopped")

    monkeypatch.setattr(recovery, "run_mesh_candidate", broken)
    assert runner.recover(lease) is True
    assert failed == [(12, "generation-failed")] and stopped == [JOB]
    assert lease.mesh_reservation() is None
    assert any("released" in line for line in lines)
