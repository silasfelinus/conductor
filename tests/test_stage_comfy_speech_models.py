import hashlib
import io
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import stage_comfy_speech_models as stage


@pytest.fixture
def snapshot(monkeypatch):
    files = {name: ("fixture:" + name).encode() for name in stage.REQUIRED}
    rows = []
    for name, data in files.items():
        row = {"path": name, "type": "file", "size": len(data)}
        if name in stage.WEIGHTS:
            row["lfs"] = {"oid": hashlib.sha256(data).hexdigest(), "size": len(data)}
        else:
            header = f"blob {len(data)}".encode() + bytes([0])
            row["oid"] = hashlib.sha1(header + data, usedforsecurity=False).hexdigest()
        rows.append(row)
    pin = {**stage.MODELS["0.6B"], "weight_sha256": hashlib.sha256(files["model.safetensors"]).hexdigest()}
    monkeypatch.setitem(stage.MODELS, "0.6B", pin)
    return files, rows


def test_manifest_rejects_missing_duplicate_unknown_or_bad_weight(snapshot):
    _, rows = snapshot
    assert len(stage.validate_manifest("0.6B", rows)) == 13
    for broken in [rows[:-1], rows + [rows[0]], rows + [{"path": "../escape", "type": "file"}]]:
        with pytest.raises(ValueError):
            stage.validate_manifest("0.6B", broken)
    bad = [{**r, "lfs": {**r["lfs"], "oid": "f" * 64}} if r["path"] == "model.safetensors" else r for r in rows]
    with pytest.raises(ValueError, match="committed pin"):
        stage.validate_manifest("0.6B", bad)


def test_stage_complete_then_verify_and_reject_corrupt_existing(tmp_path, snapshot):
    files, rows = snapshot
    manifest = stage.validate_manifest("0.6B", rows)
    requests = []
    def opener(url):
        requests.append(url)
        name = url.split("/resolve/" + stage.MODELS["0.6B"]["revision"] + "/")[1]
        return io.BytesIO(files[name])
    space = lambda _: SimpleNamespace(free=stage.RESERVE + stage.MAX_SNAPSHOT_BYTES)
    assert stage.stage_snapshot("0.6B", tmp_path, manifest, opener, space) == "staged and verified"
    assert len(requests) == 13
    target = tmp_path / stage.MODEL_SUBDIR / stage.MODELS["0.6B"]["repo"].split("/")[-1]
    assert stage.verify_snapshot(target, manifest)
    assert stage.stage_snapshot("0.6B", tmp_path, manifest, opener, space) == "already verified"
    assert len(requests) == 13
    (target / "speech_tokenizer/config.json").write_bytes(b"broken")
    with pytest.raises(ValueError, match="digest mismatch"):
        stage.stage_snapshot("0.6B", tmp_path, manifest, opener, space)
    assert (target / "speech_tokenizer/config.json").read_bytes() == b"broken"


def test_bad_download_leaves_no_final_model_directory(tmp_path, snapshot):
    _, rows = snapshot
    manifest = stage.validate_manifest("0.6B", rows)
    space = lambda _: SimpleNamespace(free=stage.RESERVE + stage.MAX_SNAPSHOT_BYTES)
    with pytest.raises(ValueError):
        stage.stage_snapshot("0.6B", tmp_path, manifest, lambda _: io.BytesIO(b"wrong"), space)
    assert not (tmp_path / stage.MODEL_SUBDIR / stage.MODELS["0.6B"]["repo"].split("/")[-1]).exists()
    assert not list((tmp_path / stage.MODEL_SUBDIR).iterdir())


def test_stage_rejects_low_space_and_redirected_path(tmp_path, snapshot):
    _, rows = snapshot
    manifest = stage.validate_manifest("0.6B", rows)
    with pytest.raises(ValueError, match="disk space"):
        stage.stage_snapshot("0.6B", tmp_path, manifest, lambda _: pytest.fail("network"), lambda _: SimpleNamespace(free=0))
    target = tmp_path / "redirect"
    try:
        target.symlink_to(tmp_path / stage.MODEL_SUBDIR, target_is_directory=True)
    except OSError:
        pytest.skip("symlinks unavailable on this runner")
    with pytest.raises(ValueError, match="redirected"):
        stage.assert_plain_path(target)


def test_reuse_existing_production_snapshot_without_download(tmp_path, snapshot):
    files, rows = snapshot
    manifest = stage.validate_manifest("0.6B", rows)
    isolated = tmp_path / "isolated"
    existing = tmp_path / "existing-comfy"
    name = stage.MODELS["0.6B"]["repo"].split("/")[-1]
    target = existing / stage.MODEL_SUBDIR / name
    for path, data in files.items():
        destination = target / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    assert stage.existing_snapshots("0.6B", (isolated, existing)) == [target]
    assert stage.reuse_snapshot("0.6B", (isolated, existing), manifest) == target
    assert not isolated.exists()
    (target / "config.json").write_bytes(b"broken")
    with pytest.raises(ValueError, match="refusing duplicate download"):
        stage.reuse_snapshot("0.6B", (isolated, existing), manifest)
    assert not isolated.exists()


def test_inventory_missing_does_not_create_directories(tmp_path):
    root = tmp_path / "absent"
    assert stage.existing_snapshots("0.6B", (root,)) == []
    assert not root.exists()
