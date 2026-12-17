"""Offline tests for the reviewed Space Couch cast clip export."""

import io
import sys
from pathlib import Path

import pytest
import yaml
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import export_couch_cast_clips as exporter  # noqa: E402


def animation(size, frames=33):
    images = []
    for index in range(frames):
        image = Image.new("RGB", size, "navy")
        ImageDraw.Draw(image).rectangle((index * 3, 32, index * 3 + 20, 60), fill="gold")
        images.append(image)
    data = io.BytesIO()
    images[0].save(data, format="WEBP", save_all=True, append_images=images[1:],
                   duration=63, lossless=True, loop=0)
    return data.getvalue()


def fake_encoder(calls):
    def encode(data, out, fps):
        assert fps == 16 and data
        calls.append(out.name)
        out.write_bytes(b"mp4")
        out.with_suffix(".webm").write_bytes(b"webm")
        return 30
    return encode


def ledger(verdict="keep (test)"):
    return {
        "subjects": [
            {"key": "intro", "asset": "game-of-captains/clips/intro/crew-pell", "size": "640x640",
             "loop": False, "verdict": verdict, "art": {"wan-clips": {"status": "DONE", "art_image_id": 11}}},
            {"key": "glance", "asset": "game-of-captains/clips/glance/crew-pell-left", "size": "640x640",
             "loop": True, "verdict": verdict, "art": {"wan-clips": {"status": "DONE", "art_image_id": 12}}},
            {"key": "pending", "asset": "game-of-captains/clips/glance/crew-pell-up", "size": "640x640",
             "loop": True},
        ]
    }


def test_exports_only_keeps_with_loop_and_once_encoders(tmp_path):
    for image_id in (11, 12):
        (tmp_path / f"{image_id}.webp").write_bytes(animation((640, 640)))
    loops, onces = [], []
    manifest = exporter.export(tmp_path, tmp_path / "review", ledger(),
                               loop_encoder=fake_encoder(loops), once_encoder=fake_encoder(onces))
    assert sorted(manifest["clips"]) == ["glance/crew-pell-left", "intro/crew-pell"]
    assert loops == ["crew-pell-left.mp4"] and onces == ["crew-pell.mp4"]
    assert manifest["clips"]["intro/crew-pell"]["loop"] is False
    assert (tmp_path / "review" / "intro" / "crew-pell.webm").exists()
    assert (tmp_path / "review" / "clips.json").exists()


def test_refuses_public_output_and_wrong_size(tmp_path):
    with pytest.raises(ValueError):
        exporter.export(tmp_path, tmp_path / "public" / "clips", ledger())
    for image_id in (11, 12):
        (tmp_path / f"{image_id}.webp").write_bytes(animation((480, 704)))
    with pytest.raises(ValueError):
        exporter.export(tmp_path, tmp_path / "review", ledger())


def test_round_ledger_names_every_cast_clip():
    data = yaml.safe_load(exporter.LEDGER.read_text(encoding="utf-8"))
    keys = {subject["asset"] for subject in data["subjects"]}
    assert len(keys) == 78
    assert len({subject["key"] for subject in data["subjects"]}) == len(data["subjects"])
    # A reroll reuses its clip's asset; every earlier attempt must be a redo, so a clip never ships twice.
    by_asset = {}
    for subject in data["subjects"]:
        by_asset.setdefault(subject["asset"], []).append(str(subject.get("verdict") or ""))
    for verdicts in by_asset.values():
        assert all(verdict.startswith("redo") for verdict in verdicts[:-1])
        assert sum(verdict.startswith("keep") for verdict in verdicts) <= 1
    assert all(key.startswith(exporter.ASSET_PREFIX) for key in keys)
    for subject in data["subjects"]:
        if subject["entity"] == "cast-glance":
            assert subject["loop"] and subject["source_image_id"] == subject["last_image_id"]
