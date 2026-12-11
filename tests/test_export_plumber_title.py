"""Private title exporter: receipt integrity and two-half assembly."""

import io
import sys
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import export_plumber_title as title  # noqa: E402


def ledger():
    return {
        "round": title.ROUND,
        "project_slug": "save-the-plumber",
        "subjects": [
            {
                "key": key, "source_image_id": start, "last_image_id": end,
                "jobs": {"wan-clips": job},
                "art": {"wan-clips": {"status": "DONE", "art_image_id": image}},
            }
            for key, start, end, job, image in (
                (title.KEYS[0], 11, 12, 21, 31),
                (title.KEYS[1], 12, 11, 22, 32),
            )
        ],
    }


def animation(color):
    frames = []
    for index in range(32):
        image = Image.new("RGB", (832, 480), color)
        ImageDraw.Draw(image).rectangle((index * 3, 5, index * 3 + 8, 12), fill="gold")
        frames.append(image)
    output = io.BytesIO()
    frames[0].save(
        output, format="WEBP", save_all=True, append_images=frames[1:],
        duration=63, lossless=True, loop=0,
    )
    return output.getvalue()


def fake_encoder(data, out, fps):
    assert fps == 16
    with Image.open(io.BytesIO(data)) as image:
        assert image.n_frames == 64
        assert image.convert("RGB").getpixel((400, 200)) == (0, 0, 128)
        image.seek(32)
        assert image.convert("RGB").getpixel((400, 200)) == (128, 0, 0)
    out.write_bytes(b"test mp4")
    out.with_suffix(".webm").write_bytes(b"test webm")
    return 56


def test_private_title_joins_two_sources(tmp_path):
    for image_id, color in ((31, "navy"), (32, "maroon")):
        (tmp_path / f"{image_id}.webp").write_bytes(animation(color))
    output = tmp_path / "review"
    manifest = title.export(ledger(), tmp_path, output, encoder=fake_encoder)
    assert manifest["status"] == "unreviewed"
    assert manifest["sourceJoinFrame"] == 32
    assert manifest["encodedFrames"] == 56
    assert [source["artImageId"] for source in manifest["sources"]] == [31, 32]
    for asset in manifest["assets"].values():
        assert title.digest((output / asset["file"]).read_bytes()) == asset["sha256"]
    with Image.open(output / "title-performance.webp") as poster:
        assert poster.n_frames == 1
    with pytest.raises(FileExistsError):
        title.export(ledger(), tmp_path, output, encoder=fake_encoder)
    with pytest.raises(ValueError, match="public tree"):
        title.export(ledger(), tmp_path, tmp_path / "public" / "title", encoder=fake_encoder)


def test_requires_completed_reversed_endpoints():
    invalid = ledger()
    invalid["subjects"][1]["art"]["wan-clips"]["status"] = "PENDING"
    with pytest.raises(ValueError, match="completed"):
        title.receipts(invalid)
    invalid = ledger()
    invalid["subjects"][1]["last_image_id"] = 99
    with pytest.raises(ValueError, match="original pose"):
        title.receipts(invalid)


def test_still_does_not_export(tmp_path):
    Image.new("RGB", (832, 480), "navy").save(tmp_path / "31.webp")
    output = tmp_path / "review"
    with pytest.raises(ValueError, match="two seconds"):
        title.export(ledger(), tmp_path, output, encoder=fake_encoder)
    assert not output.exists()
