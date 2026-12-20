"""Synthetic trusted subprocess and GLB preflight tests; no live Blender/GPU."""
import hashlib
import json
import struct
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_mesh_validation import BlenderMeshValidator, MeshRejected, preflight_glb
from relay_subprocess import background_creation_flags

JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "payload": {"media": "mesh-3d", "mesh3d": {"schemaVersion": 1,
                   "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}


def glb(extra=None):
    doc = {"asset": {"version": "2.0"}, "meshes": [{}], "buffers": [{"byteLength": 4}]}
    doc.update(extra or {})
    raw = json.dumps(doc).encode()
    raw += b" " * (-len(raw) % 4)
    return (struct.pack("<4sIIII", b"glTF", 2, 32 + len(raw), len(raw), 0x4E4F534A)
            + raw + struct.pack("<II", 4, 0x004E4942) + b"1234")


def sha(data):
    return hashlib.sha256(data).hexdigest()


@pytest.fixture
def staged(tmp_path):
    folder = tmp_path / "artjob-12-attempt-2"
    folder.mkdir()
    data = glb()
    (folder / "model.glb").write_bytes(data)
    receipt = {"schemaVersion": 1, "status": "staged-candidate", "approval": "not-reviewed",
               "geometryOnly": True, "jobId": 12, "attempt": 2, "referenceArtImageId": 5,
               "profile": "mv-turbo", "seed": 42, "promptId": "prompt-1",
               "artifact": {"filename": "model.glb", "bytes": len(data), "sha256": sha(data)}}
    (folder / "receipt.json").write_text(json.dumps(receipt))
    return folder, data


def test_reject_external_and_truncated_glb():
    preflight_glb(glb())
    for data in (glb({"images": [{"uri": "file:///private.png"}]}),
                 glb({"extensionsRequired": ["UNKNOWN"]}), glb()[:-1]):
        with pytest.raises(ValueError):
            preflight_glb(data)


def test_validate_resume_and_delivery(staged, tmp_path, monkeypatch):
    folder, data = staged
    calls = []
    monkeypatch.setenv("KR_API_TOKEN", "fixture-only")
    def run(args, **kwargs):
        calls.append(args)
        assert "--disable-autoexec" in args and kwargs["shell"] is False
        assert kwargs["creationflags"] == background_creation_flags()
        assert "KR_API_TOKEN" not in kwargs["env"]
        assert Path(args[-3]).read_bytes() == data
        Path(args[-2]).write_text(json.dumps({"schemaVersion": 1, "blenderVersion": "5.2.5",
                                             "meshObjects": 1, "triangles": 12}))
        return SimpleNamespace(returncode=0)
    validator = BlenderMeshValidator(sys.executable, run=run)
    receipt = validator.validate(JOB, staging_root=tmp_path)
    assert receipt == validator.validate(JOB, staging_root=tmp_path)
    assert len(calls) == 1
    assert receipt["sourceReceiptSha256"] == sha((folder / "receipt.json").read_bytes())
    assert (folder / "validated.glb").read_bytes() == data
    (folder / "validated.glb").write_bytes(b"corrupt")
    with pytest.raises(ValueError):
        validator.validate(JOB, staging_root=tmp_path)


def test_rejected_import_does_not_publish(staged, tmp_path):
    folder, _ = staged
    validator = BlenderMeshValidator(sys.executable, run=lambda *a, **k: SimpleNamespace(returncode=1))
    with pytest.raises(ValueError, match="Blender rejected"):
        validator.validate(JOB, staging_root=tmp_path)
    assert not (folder / "validation.json").exists()
    assert not (folder / "validated.glb").exists()


def test_oversize_geometry_derivative_is_bound_and_resumable(staged, tmp_path):
    folder, data = staged
    derivative = glb({"extras": {"fixture": "optimized"}})
    calls = []

    def run(args, **kwargs):
        calls.append(args)
        assert Path(args[-3]).read_bytes() == data
        Path(args[-1]).write_bytes(derivative)
        Path(args[-2]).write_text(json.dumps({
            "schemaVersion": 1, "blenderVersion": "5.2.5", "meshObjects": 1,
            "sourceTriangles": 240_000, "triangles": 90_000,
            "optimization": "blender-decimate-collapse",
        }))
        return SimpleNamespace(returncode=0)

    validator = BlenderMeshValidator(sys.executable, run=run)
    receipt = validator.validate(JOB, staging_root=tmp_path)
    assert receipt == validator.validate(JOB, staging_root=tmp_path)
    assert len(calls) == 1
    assert (folder / "model.glb").read_bytes() == data
    assert (folder / "validated.glb").read_bytes() == derivative
    assert receipt["sourceArtifactSha256"] == sha(data)
    assert receipt["artifact"]["sha256"] == sha(derivative)
    assert receipt["metrics"]["triangles"] == 90_000


def test_oversize_derivative_requires_valid_metrics_and_bytes(staged, tmp_path):
    folder, _ = staged

    def run(args, **kwargs):
        Path(args[-1]).write_bytes(glb({"extras": {"fixture": "optimized"}}))
        Path(args[-2]).write_text(json.dumps({
            "schemaVersion": 1, "blenderVersion": "5.2.5", "meshObjects": 1,
            "sourceTriangles": 240_000, "triangles": 100_001,
            "optimization": "blender-decimate-collapse",
        }))
        return SimpleNamespace(returncode=0)

    with pytest.raises(ValueError, match="Invalid Blender geometry metrics"):
        BlenderMeshValidator(sys.executable, run=run).validate(JOB, staging_root=tmp_path)
    assert not (folder / "validation.json").exists()
    assert not (folder / "validated.glb").exists()

def test_runtime_candidate_preserves_delivered_source(tmp_path, monkeypatch):
    from prepare_runtime_mesh import prepare
    source = tmp_path / "delivered.glb"
    output = tmp_path / "candidate"
    data = glb()
    derivative = glb({"extras": {"fixture": "runtime"}})
    source.write_bytes(data)
    monkeypatch.setenv("KR_API_TOKEN", "fixture-only")

    def run(args, **kwargs):
        assert args[-1] == "10000"
        assert Path(args[-4]).read_bytes() == data
        assert "--disable-autoexec" in args and "KR_API_TOKEN" not in kwargs["env"]
        Path(args[-2]).write_bytes(derivative)
        Path(args[-3]).write_text(json.dumps({
            "schemaVersion": 1, "blenderVersion": "5.2.5",
            "meshObjects": 1, "sourceTriangles": 90_000, "triangles": 9_000,
            "optimization": "blender-decimate-collapse",
        }))
        return SimpleNamespace(returncode=0)

    receipt = prepare(source, sha(data), Path(sys.executable), output, run=run)
    assert receipt["approval"] == "not-reviewed"
    assert receipt["sourceSha256"] == sha(data)
    assert receipt["artifact"]["sha256"] == sha(derivative)
    assert source.read_bytes() == data
    assert (output / "model.glb").read_bytes() == derivative
    assert json.loads((output / "receipt.json").read_text()) == receipt
    with pytest.raises(ValueError, match="new absolute"):
        prepare(source, sha(data), Path(sys.executable), output, run=run)


def test_runtime_candidate_refuses_source_mismatch_and_oversize(tmp_path):
    from prepare_runtime_mesh import prepare
    source = tmp_path / "delivered.glb"
    output = tmp_path / "candidate"
    data = glb()
    source.write_bytes(data)

    def run(args, **kwargs):
        Path(args[-2]).write_bytes(glb({"extras": {"fixture": "oversize"}}))
        Path(args[-3]).write_text(json.dumps({
            "schemaVersion": 1, "blenderVersion": "5.2.5",
            "meshObjects": 1, "sourceTriangles": 90_000, "triangles": 10_001,
            "optimization": "blender-decimate-collapse",
        }))
        return SimpleNamespace(returncode=0)

    with pytest.raises(ValueError, match="Source SHA-256"):
        prepare(source, "0" * 64, Path(sys.executable), output, run=run)
    with pytest.raises(ValueError, match="Invalid runtime candidate metrics"):
        prepare(source, sha(data), Path(sys.executable), output, run=run)
    assert not output.exists()


def test_named_rejection_is_final_but_a_crash_is_not(staged, tmp_path):
    folder, _ = staged

    def reject(args, **_kwargs):
        Path(args[-2]).write_text(json.dumps({"schemaVersion": 1, "rejected": "degenerate-triangle"}))
        return SimpleNamespace(returncode=1)

    with pytest.raises(MeshRejected, match="degenerate-triangle") as caught:
        BlenderMeshValidator(sys.executable, run=reject).validate(JOB, staging_root=tmp_path)
    assert caught.value.reason == "degenerate-triangle"
    assert caught.value.detail is None

    detail = {"stage": "source", "triangles": 2_345_678, "meshObjects": 1}

    def too_big(args, **_kwargs):
        Path(args[-2]).write_text(json.dumps({"schemaVersion": 1, "rejected": "over-budget",
                                              "detail": detail}))
        return SimpleNamespace(returncode=1)

    with pytest.raises(MeshRejected, match="over-budget") as caught:
        BlenderMeshValidator(sys.executable, run=too_big).validate(JOB, staging_root=tmp_path)
    assert caught.value.detail == detail

    def garbled(args, **_kwargs):
        Path(args[-2]).write_text(json.dumps({"schemaVersion": 1, "rejected": "over-budget",
                                              "detail": {"stage": "source", "triangles": "lots"}}))
        return SimpleNamespace(returncode=1)

    # Malformed counts are dropped; the verdict itself stays final.
    with pytest.raises(MeshRejected, match="over-budget") as caught:
        BlenderMeshValidator(sys.executable, run=garbled).validate(JOB, staging_root=tmp_path)
    assert caught.value.detail is None

    def unknown(args, **_kwargs):
        Path(args[-2]).write_text(json.dumps({"schemaVersion": 1, "rejected": "made-up"}))
        return SimpleNamespace(returncode=1)

    for run in (unknown, lambda *a, **k: SimpleNamespace(returncode=-11)):
        with pytest.raises(ValueError, match="exit=") as caught:
            BlenderMeshValidator(sys.executable, run=run).validate(JOB, staging_root=tmp_path)
        assert not isinstance(caught.value, MeshRejected)
    assert not (folder / "validation.json").exists()
