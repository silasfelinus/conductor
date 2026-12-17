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


def write_heroine_sources(directory, heroine, count=17):
    for ids in exporter.HEROINES[heroine]["clips"].values():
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


@pytest.mark.parametrize("heroine", ["marisol", "tala"])
def test_heroine_atlas_uses_own_pins_and_asset_name(tmp_path, heroine):
    write_heroine_sources(tmp_path, heroine)
    output = tmp_path / "review"
    manifest = exporter.export(tmp_path, output, heroine=heroine)
    pins = exporter.HEROINES[heroine]
    pip_ids = {i for ids in exporter.PIP_CLIPS.values() for i in ids}
    assert manifest["heroine"] == heroine
    assert manifest["asset"] == f"{heroine}-motion.webp"
    assert (output / f"{heroine}-motion.webp").exists()
    assert (output / f"{heroine}-motion.json").exists()
    assert not (output / "pip-motion.webp").exists()
    assert list(manifest["clips"]) == list(pins["clips"])
    # Run (both) and Tala's climb wait for reviewed replacements; Marisol's
    # climb pair passed the 2026-12-13 MOTION-2 review.
    assert "run" not in manifest["clips"]
    if heroine == "marisol":
        assert manifest["clips"]["climb"]["sourceImageIds"] == [289313, 289314]
        assert manifest["clips"]["climb"]["loop"] is True
    else:
        assert "climb" not in manifest["clips"]
    for name, clip in manifest["clips"].items():
        assert clip["sourceImageIds"] == list(pins["clips"][name])
        assert pip_ids.isdisjoint(clip["sourceImageIds"])
    assert manifest["clips"]["hurt"]["sourceFrames"] == {
        str(pins["clips"]["hurt"][0]): [3, 16]
    }


def test_tala_skid_trim_and_heroine_validation(tmp_path):
    write_heroine_sources(tmp_path, "tala")
    manifest = exporter.export(tmp_path, tmp_path / "out", heroine="tala")
    skid = manifest["clips"]["skid"]
    assert skid["sourceFrames"] == {"289094": [2, 12]}
    assert skid["count"] == round(11 * 63 * 16 / 1000)
    with pytest.raises(ValueError):
        exporter.export(tmp_path, tmp_path / "bad", heroine="nobody")
    with pytest.raises(ValueError):
        exporter.export(tmp_path, tmp_path / "bad", omit=("run",), heroine="tala")


def test_pip_default_unchanged(tmp_path):
    write_sources(tmp_path)
    manifest = exporter.export(tmp_path, tmp_path / "out")
    assert manifest["heroine"] == "pip"
    assert manifest["asset"] == "pip-motion.webp"
    assert exporter.HEROINES["pip"]["clips"] is exporter.CLIPS


def test_multi_span_trim_joins_ranges_in_order(tmp_path):
    path = tmp_path / "clip.webp"
    frames = [frame(i % 2) for i in range(2)]
    frames += [frame(5 + i % 2) for i in range(4)]  # rejected transition frames
    frames += [frame(3 + i % 2) for i in range(11)]
    frames[0].save(
        path, save_all=True, append_images=frames[1:], duration=63, lossless=True
    )
    kept = exporter.sample_clip(path, ((0, 1), (6, 16)))
    assert len(kept) == round(13 * 63 * 16 / 1000)
    boxes = {f.getchannel("A").getbbox() for f in kept}
    # The rejected transition frames are never sampled.
    assert boxes.isdisjoint({(13, 5, 29, 28), (14, 5, 30, 28)})
    assert (8, 5, 24, 28) in boxes and (12, 5, 28, 28) in boxes
    for bad in (((6, 16), (0, 1)), ((0, 6), (6, 16)), ((0, 1), (6, 17))):
        with pytest.raises(ValueError):
            exporter.sample_clip(path, bad)
    assert exporter.trim_record((3, 16)) == [3, 16]
    assert exporter.trim_record(((0, 1), (6, 16))) == [[0, 1], [6, 16]]


def test_jiwoo_pins_reviewed_idle_and_trimmed_jump(tmp_path):
    write_heroine_sources(tmp_path, "jiwoo")
    manifest = exporter.export(tmp_path, tmp_path / "out", heroine="jiwoo")
    assert manifest["asset"] == "jiwoo-motion.webp"
    assert list(manifest["clips"]) == ["idle", "jump", "landing", "hurt"]
    # Landing 290249 is kept whole; rejected skid 290250 and hurt 290251 are absent.
    assert manifest["clips"]["landing"]["sourceImageIds"] == [290249]
    assert "sourceFrames" not in manifest["clips"]["landing"]
    assert manifest["clips"]["idle"]["sourceImageIds"] == [290098]
    jump = manifest["clips"]["jump"]
    # 290099 (MOTION-1) was rejected; the MOTION-2 seed 290183 is trimmed.
    assert jump["sourceImageIds"] == [290183]
    assert jump["sourceFrames"] == {"290183": [[0, 1], [6, 16]]}
    assert jump["count"] == round(13 * 63 * 16 / 1000)
    assert jump["loop"] is False
    # MOTION-4 hurt 290316 keeps only frames 8-16; skid stays absent.
    hurt = manifest["clips"]["hurt"]
    assert hurt["sourceImageIds"] == [290316]
    assert hurt["sourceFrames"] == {"290316": [8, 16]}
    assert hurt["loop"] is False
    assert "skid" not in manifest["clips"]


def test_odette_pins_reviewed_idle_jump_and_trimmed_hurt(tmp_path):
    write_heroine_sources(tmp_path, "odette")
    manifest = exporter.export(tmp_path, tmp_path / "out", heroine="odette")
    assert manifest["asset"] == "odette-motion.webp"
    assert list(manifest["clips"]) == ["idle", "jump", "hurt"]
    assert manifest["clips"]["idle"]["sourceImageIds"] == [290252]
    assert manifest["clips"]["idle"]["loop"] is True
    assert manifest["clips"]["jump"]["sourceImageIds"] == [290318]
    assert "sourceFrames" not in manifest["clips"]["jump"]
    assert manifest["clips"]["hurt"]["sourceFrames"] == {"290324": [4, 16]}
    for absent in ("landing", "skid", "climb", "run"):
        assert absent not in manifest["clips"]


def test_hodan_pins_reviewed_idle_jump_and_landing(tmp_path):
    write_heroine_sources(tmp_path, "hodan")
    manifest = exporter.export(tmp_path, tmp_path / "out", heroine="hodan")
    assert manifest["asset"] == "hodan-motion.webp"
    assert list(manifest["clips"]) == ["idle", "jump", "landing"]
    # Seed-b clips are kept whole; ghosted seed-a twins 290339/290341 are absent.
    assert manifest["clips"]["jump"]["sourceImageIds"] == [290340]
    assert manifest["clips"]["landing"]["sourceImageIds"] == [290342]
    for clip in manifest["clips"].values():
        assert "sourceFrames" not in clip
    for absent in ("run", "climb", "skid", "hurt"):
        assert absent not in manifest["clips"]


def test_priya_pins_reviewed_idle_landing_and_trimmed_jump(tmp_path):
    write_heroine_sources(tmp_path, "priya")
    manifest = exporter.export(tmp_path, tmp_path / "out", heroine="priya")
    assert manifest["asset"] == "priya-motion.webp"
    assert list(manifest["clips"]) == ["idle", "jump", "landing"]
    assert manifest["clips"]["idle"]["sourceImageIds"] == [290347]
    assert manifest["clips"]["landing"]["sourceImageIds"] == [290375]
    jump = manifest["clips"]["jump"]
    assert jump["sourceImageIds"] == [290373]
    assert jump["sourceFrames"] == {"290373": [[0, 1], [8, 16]]}
    assert jump["count"] == round(11 * 63 * 16 / 1000)
    for absent in ("run", "climb", "skid", "hurt"):
        assert absent not in manifest["clips"]


def test_matte_clears_isolated_border_speck():
    image = frame()
    image.putpixel((31, 0), (222, 220, 218))
    image.putpixel((0, 31), (222, 220, 218))
    result = exporter.matte(image)
    assert result.getpixel((31, 0))[3] == 0
    assert result.getpixel((0, 31))[3] == 0
    assert result.getchannel("A").getbbox() == (8, 5, 24, 28)
