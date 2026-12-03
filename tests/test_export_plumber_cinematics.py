"""Offline tests for the pinned Plumber cinematic preparation pipeline."""

import io
import sys
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import export_plumber_cinematics as exporter  # noqa: E402


def animation():
    frames = []
    for index in range(64):
        image = Image.new("RGB", (832, 480), "navy")
        ImageDraw.Draw(image).rectangle(
            (index * 3, 32, index * 3 + 20, 60), fill="gold"
        )
        frames.append(image)
    data = io.BytesIO()
    frames[0].save(
        data,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=63,
        lossless=True,
        loop=0,
    )
    return data.getvalue()


def fake_encoder(data, out, fps):
    assert fps == 16
    assert data
    out.write_bytes(b"test mp4")
    out.with_suffix(".webm").write_bytes(b"test webm")
    return 56


def test_private_export_and_source_identity(tmp_path):
    source = animation()
    for _, image_id in exporter.CLIPS.values():
        (tmp_path / f"{image_id}.webp").write_bytes(source)
    output = tmp_path / "review"
    manifest = exporter.export(tmp_path, output, encoder=fake_encoder)
    assert manifest["status"] == "unreviewed"
    assert len(manifest["clips"]) == 4
    discovery = manifest["clips"]["intro-discovery"]
    assert discovery["artJobId"] == 43383
    assert discovery["artImageId"] == 251358
    assert discovery["sourceFrames"] == 64
    assert discovery["sourceDurationMs"] == 4032
    assert discovery["encodedFrames"] == 56
    assert discovery["sourceSha256"] == exporter.digest(source)
    for name, clip in manifest["clips"].items():
        for asset in clip["assets"].values():
            content = (output / asset["file"]).read_bytes()
            assert len(content) == asset["bytes"]
            assert exporter.digest(content) == asset["sha256"]
        with Image.open(output / f"{name}.webp") as poster:
            assert poster.size == (832, 480)
            assert poster.n_frames == 1
    with pytest.raises(FileExistsError):
        exporter.export(tmp_path, output, encoder=fake_encoder)
    with pytest.raises(ValueError, match="public tree"):
        exporter.export(tmp_path, tmp_path / "public" / "review")


def test_invalid_source_does_not_create_output(tmp_path):
    output = tmp_path / "review"
    image = Image.new("RGB", (832, 480), "navy")
    image.save(tmp_path / "251358.webp")
    with pytest.raises(ValueError, match="animated clip"):
        exporter.export(tmp_path, output, encoder=fake_encoder)
    assert not output.exists()
