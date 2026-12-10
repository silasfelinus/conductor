"""Offline sprite atlas regression tests using synthetic animated WebPs."""

import sys
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import export_plumber_pip_atlas as exporter  # noqa: E402


def frame(offset=0):
    image = Image.new("RGB", (32, 32), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((8 + offset, 5, 23 + offset, 27), fill="navy")
    draw.rectangle((12 + offset, 9, 15 + offset, 12), fill="white")
    return image


def write_sources(directory, count=17):
    """WAN renders are 17 frames; write one synthetic source per pinned ID."""
    for ids in exporter.CLIPS.values():
        for image_id in ids:
            frames = [frame(i % 3) for i in range(count)]
            frames[0].save(
                directory / f"{image_id}.webp",
                save_all=True,
                append_images=frames[1:],
                duration=63,
                lossless=True,
                loop=0,
            )


def test_border_matte_keeps_white_inside_outline():
    result = exporter.matte(frame())
    assert result.getpixel((0, 0))[3] == 0
    assert result.getpixel((13, 10)) == (255, 255, 255, 255)
    assert result.getchannel("A").getbbox() == (8, 5, 24, 28)
    with pytest.raises(ValueError):
        exporter.matte(Image.new("RGB", (32, 32), "white"))


def test_export_pins_sources_and_common_foot_anchor(tmp_path):
    write_sources(tmp_path)
    output = tmp_path / "review"
    manifest = exporter.export(tmp_path, output)
    assert manifest["status"] == "unreviewed"
    assert manifest["clips"]["run"]["sourceImageIds"] == [279511, 279512]
    assert manifest["clips"]["run"]["count"] == 34
    assert manifest["clips"]["idle"]["fps"] == 16
    assert manifest["clips"]["jump"]["loop"] is False
    with Image.open(output / "pip-motion.webp") as atlas:
        assert atlas.mode == "RGBA"
        assert atlas.size == (
            exporter.COLS * exporter.CELL,
            manifest["rows"] * exporter.CELL,
        )
        cell = atlas.crop((0, 0, exporter.CELL, exporter.CELL))
        assert cell.getchannel("A").getbbox()[3] == exporter.PIVOT[1]
    with pytest.raises(FileExistsError):
        exporter.export(tmp_path, output)


def test_reviewed_export_omits_rejected_clip(tmp_path):
    write_sources(tmp_path)
    manifest = exporter.export(
        tmp_path, tmp_path / "out", omit=("climb",), reviewed="test review"
    )
    assert manifest["status"] == "reviewed"
    assert "climb" not in manifest["clips"]
    assert manifest["review"] == {"note": "test review", "omitted": ["climb"]}
    assert manifest["clips"]["idle"]["first"] == 0
    total = sum(c["count"] for c in manifest["clips"].values())
    assert manifest["rows"] == -(-total // exporter.COLS)
    for bad in (("idle",), ("nope",), tuple(exporter.CLIPS)):
        with pytest.raises(ValueError):
            exporter.export(tmp_path, tmp_path / "bad", omit=bad)


def test_reject_still_source(tmp_path):
    path = tmp_path / "still.webp"
    frame().save(path, lossless=True)
    with pytest.raises(ValueError):
        exporter.sample_clip(path)


def test_skid_and_hurt_use_only_reviewed_source_frames(tmp_path):
    write_sources(tmp_path)
    manifest = exporter.export(tmp_path, tmp_path / "out")
    skid = manifest["clips"]["skid"]
    hurt = manifest["clips"]["hurt"]
    assert skid["sourceImageIds"] == [287808]
    assert skid["sourceFrames"] == {"287808": [6, 16]}
    assert hurt["sourceFrames"] == {"287809": [8, 16]}
    assert skid["loop"] is False and hurt["loop"] is False
    # 11 and 9 kept frames at 63 ms, resampled to 16 fps.
    assert skid["count"] == round(11 * 63 * 16 / 1000)
    assert hurt["count"] == round(9 * 63 * 16 / 1000)
    assert "sourceFrames" not in manifest["clips"]["idle"]
    assert hurt["first"] == skid["first"] + skid["count"]


def test_frame_range_selects_and_validates(tmp_path):
    path = tmp_path / "clip.webp"
    # Alternate offsets so the encoder cannot merge identical neighbours.
    frames = [frame(i % 2) for i in range(5)] + [frame(3 + i % 2) for i in range(12)]
    frames[0].save(
        path, save_all=True, append_images=frames[1:], duration=63, lossless=True
    )
    kept = exporter.sample_clip(path, (5, 16))
    boxes = {f.getchannel("A").getbbox() for f in kept}
    assert boxes == {(11, 5, 27, 28), (12, 5, 28, 28)}
    for bad in ((5, 17), (-1, 4), (9, 8)):
        with pytest.raises(ValueError):
            exporter.sample_clip(path, bad)
    with pytest.raises(ValueError):
        exporter.sample_clip(path, (14, 16))  # too short to animate
