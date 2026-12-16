"""Local synthetic transfer tests: no NAS, GPU or server calls."""
import hashlib
import json
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_mesh_delivery import deliver_validated_mesh

JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "payload": {"media": "mesh-3d", "mesh3d": {"schemaVersion": 1,
                   "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}
ATTEMPT = "artjob-12-attempt-2"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def blob(suffix):
    return struct.pack("<4sIIII", b"glTF", 2, 24, 4, 0x4E4F534A) + suffix


def artifact(name, data):
    return {"filename": name, "bytes": len(data), "sha256": digest(data)}


@pytest.fixture
def sample(tmp_path):
    stage, target = tmp_path / "stage", tmp_path / "private"
    stage.mkdir()
    target.mkdir()
    folder = stage / ATTEMPT
    folder.mkdir()
    source, result = blob(b"{}  "), blob(b"{ } ")
    (folder / "model.glb").write_bytes(source)
    (folder / "validated.glb").write_bytes(result)
    staged = {"schemaVersion": 1, "status": "staged-candidate", "approval": "not-reviewed",
              "geometryOnly": True, "jobId": 12, "attempt": 2, "referenceArtImageId": 5,
              "profile": "mv-turbo", "seed": 42, "promptId": "prompt-1", "artifact": artifact("model.glb", source)}
    raw = json.dumps(staged).encode()
    (folder / "receipt.json").write_bytes(raw)
    validation = {"schemaVersion": 1, "status": "validated", "validator": "blender",
                  "validatorVersion": "synthetic fixture only", "sourceReceiptSha256": digest(raw),
                  "artifact": artifact("validated.glb", result)}
    roots = {"staging_root": stage, "delivery_root": target}
    return folder, target, validation, roots, result


def test_wait_then_transfer_resume(sample):
    folder, target, validation, roots, result = sample
    assert deliver_validated_mesh(JOB, **roots) is None
    assert not list(target.iterdir())
    (folder / "validation.json").write_text(json.dumps(validation))
    (target / ATTEMPT).mkdir()
    (target / ATTEMPT / "model.glb").write_bytes(result)  # interrupted before marker
    receipt = deliver_validated_mesh(JOB, **roots)
    assert receipt == deliver_validated_mesh(JOB, **roots)
    assert receipt["approval"] == "not-catalogued"
    assert receipt["artifact"]["sha256"] == digest(result)
    assert json.loads((target / ATTEMPT / "delivery.json").read_text()) == receipt
    assert (folder / "validated.glb").read_bytes() == result


def test_reject_stale_validation_and_corruption(sample):
    folder, target, validation, roots, result = sample
    marker = folder / "validation.json"
    marker.write_text(json.dumps({**validation, "sourceReceiptSha256": "0" * 64}))
    with pytest.raises(ValueError, match="does not bind"):
        deliver_validated_mesh(JOB, **roots)
    marker.write_text(json.dumps(validation))
    (folder / "validated.glb").write_bytes(result + b"x")
    with pytest.raises(ValueError):
        deliver_validated_mesh(JOB, **roots)
    assert not list(target.iterdir())


def test_conflicting_destination_is_not_overwritten(sample):
    folder, target, validation, roots, _ = sample
    (folder / "validation.json").write_text(json.dumps(validation))
    dest = target / ATTEMPT
    dest.mkdir()
    (dest / "model.glb").write_bytes(b"conflicting")
    with pytest.raises(ValueError):
        deliver_validated_mesh(JOB, **roots)
    assert (dest / "model.glb").read_bytes() == b"conflicting"
    assert not (dest / "delivery.json").exists()


def test_reject_wrong_attempt_and_overlapping_root(sample):
    folder, target, validation, roots, _ = sample
    (folder / "validation.json").write_text(json.dumps(validation))
    receipt = folder / "receipt.json"
    raw = json.loads(receipt.read_text())
    receipt.write_text(json.dumps({**raw, "jobId": 99}))
    with pytest.raises(ValueError, match="reserved attempt"):
        deliver_validated_mesh(JOB, **roots)
    with pytest.raises(ValueError, match="separate"):
        deliver_validated_mesh(JOB, **{**roots, "delivery_root": folder})
    assert not list(target.iterdir())
