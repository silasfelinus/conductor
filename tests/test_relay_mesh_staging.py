"""Synthetic local staging fixtures; no GPU, remote mounts or API calls."""
import hashlib
import json
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_mesh_staging import stage_mesh_candidate
from relay_mesh_delivery import read_staged_candidate

JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "payload": {"media": "mesh-3d", "mesh3d": {"schemaVersion": 1,
                   "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}
ATTEMPT = "artjob-12-attempt-2"


@pytest.fixture
def fixture(tmp_path):
    roots = {k: tmp_path / k for k in ("input_root", "output_root", "staging_root")}
    for root in roots.values():
        root.mkdir()
    raw = b"\x89PNG\r\n\x1a\nfixture"
    ref = f"kr-mesh/{ATTEMPT}/reference-{hashlib.sha256(raw).hexdigest()}.png"
    out = f"holodeck/benchmark/{ATTEMPT}/mesh_00001_.glb"
    data = struct.pack("<4sIIII", b"glTF", 2, 24, 4, 0x4E4F534A) + b"{}  "
    for path, content in ((roots["input_root"] / ref, raw), (roots["output_root"] / out, data)):
        path.parent.mkdir(parents=True)
        path.write_bytes(content)
    candidate = {"schemaVersion": 1, "jobId": ATTEMPT, "promptId": "prompt-1",
                 "profile": "mv-turbo", "seed": 42, "status": "candidate", "geometryOnly": True,
                 "approval": "not-reviewed", "reference": ref, "output": out,
                 "inspection": {"schemaVersion": 1, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}}
    return roots, candidate, data


def test_resume_without_overwrite_and_bind_reference(fixture):
    roots, candidate, data = fixture
    folder = roots["staging_root"] / ATTEMPT
    folder.mkdir()
    (folder / "model.glb").write_bytes(data)  # simulate interruption before receipt
    first = stage_mesh_candidate(JOB, candidate, **roots)
    assert first == stage_mesh_candidate(JOB, candidate, **roots)
    assert first["status"] == "staged-candidate" and first["approval"] == "not-reviewed"
    assert first["referenceArtImageId"] == 5 and first["attempt"] == 2
    assert first["artifact"]["sha256"] == hashlib.sha256(data).hexdigest()
    assert json.loads((folder / "receipt.json").read_bytes()) == first
    assert (folder / "model.glb").read_bytes() == data
    assert (roots["output_root"] / candidate["output"]).read_bytes() == data


def test_reject_changed_output_and_reference(fixture):
    roots, candidate, data = fixture
    output = roots["output_root"] / candidate["output"]
    output.write_bytes(data + b"x")
    with pytest.raises(ValueError, match="match inspection"):
        stage_mesh_candidate(JOB, candidate, **roots)
    output.write_bytes(data)
    (roots["input_root"] / candidate["reference"]).write_bytes(b"changed")
    with pytest.raises(ValueError, match="Reference changed"):
        stage_mesh_candidate(JOB, candidate, **roots)
    assert not list(roots["staging_root"].iterdir())


def test_reject_attempt_mismatch_paths_and_conflicts(fixture):
    roots, candidate, data = fixture
    with pytest.raises(ValueError, match="match job"):
        stage_mesh_candidate(JOB, {**candidate, "jobId": "artjob-12-attempt-1"}, **roots)
    with pytest.raises(ValueError, match="outside attempt"):
        stage_mesh_candidate(JOB, {**candidate, "output": "../other.glb"}, **roots)
    with pytest.raises(ValueError, match="disjoint"):
        stage_mesh_candidate(JOB, candidate, **{**roots, "staging_root": roots["output_root"]})
    folder = roots["staging_root"] / ATTEMPT
    folder.mkdir()
    (folder / "model.glb").write_bytes(b"conflict")
    with pytest.raises(ValueError):
        stage_mesh_candidate(JOB, candidate, **roots)
    assert (folder / "model.glb").read_bytes() == b"conflict"
    assert not (folder / "receipt.json").exists()


def test_receipt_conflict_does_not_replace(fixture):
    roots, candidate, _ = fixture
    stage_mesh_candidate(JOB, candidate, **roots)
    receipt = roots["staging_root"] / ATTEMPT / "receipt.json"
    old = receipt.read_bytes()
    with pytest.raises(ValueError):
        stage_mesh_candidate(JOB, {**candidate, "promptId": "different"}, **roots)
    assert receipt.read_bytes() == old


def test_resume_committed_candidate_without_comfy(fixture):
    roots, candidate, data = fixture
    assert read_staged_candidate(JOB, staging_root=roots["staging_root"]) is None
    receipt = stage_mesh_candidate(JOB, candidate, **roots)
    (roots["output_root"] / candidate["output"]).unlink()
    (roots["input_root"] / candidate["reference"]).unlink()
    assert read_staged_candidate(JOB, staging_root=roots["staging_root"]) == receipt
    folder = roots["staging_root"] / ATTEMPT
    (folder / "model.glb").write_bytes(data[:-1] + b"x")
    with pytest.raises(ValueError, match="digest"):
        read_staged_candidate(JOB, staging_root=roots["staging_root"])


def test_staged_receipt_wrong_identity_refuses_resume(fixture):
    roots, candidate, _ = fixture
    stage_mesh_candidate(JOB, candidate, **roots)
    wrong = {**JOB, "payload": {"media": "mesh-3d", "mesh3d": {
        **JOB["payload"]["mesh3d"], "seed": 43}}}
    with pytest.raises(ValueError, match="does not match"):
        read_staged_candidate(wrong, staging_root=roots["staging_root"])
