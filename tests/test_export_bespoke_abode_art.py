import sys
from pathlib import Path

import pytest
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import export_bespoke_abode_art as exporter  # noqa: E402


def test_export_jobs_uses_keep_lane_and_skips_existing(tmp_path):
    subjects = [
        {
            "key": "sofa",
            "keep_lane": "zimage",
            "asset": "items/sofa",
            "art": {"krea2": {"art_image_id": 1}, "zimage": {"art_image_id": 2}},
        },
        {"key": "no-keep", "asset": "items/x", "art": {"krea2": {"art_image_id": 3}}},
        {"key": "pending", "keep_lane": "krea2", "asset": "items/y", "art": {"krea2": {}}},
        {
            "key": "oak",
            "keep_lane": "krea2-texture",
            "asset": "surfaces/oak",
            "art": {"krea2-texture": {"art_image_id": 4}},
        },
    ]
    jobs = exporter.export_jobs(subjects, tmp_path)
    assert [(key, image_id, kind) for key, image_id, kind, _ in jobs] == [
        ("sofa", 2, "items"),
        ("oak", 4, "surfaces"),
    ]
    target = jobs[0][3]
    assert target == tmp_path / "public/bespoke-abode/items/sofa.webp"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"x")
    assert [key for key, *_ in exporter.export_jobs(subjects, tmp_path)] == ["oak"]
    assert [key for key, *_ in exporter.export_jobs(subjects, tmp_path, force=True)] == [
        "sofa",
        "oak",
    ]


def test_export_jobs_rejects_unknown_asset_folder(tmp_path):
    with pytest.raises(ValueError):
        exporter.export_jobs(
            [{"key": "k", "keep_lane": "a", "asset": "misc/k", "art": {"a": {"art_image_id": 1}}}],
            tmp_path,
        )


def test_trim_alpha_drops_haze_and_crops():
    image = Image.new("RGBA", (100, 80), (0, 0, 0, 0))
    for x in range(100):
        image.putpixel((x, 0), (200, 200, 200, 5))
    for x in range(30, 60):
        for y in range(20, 50):
            image.putpixel((x, y), (255, 0, 0, 255))
    trimmed = exporter.trim_alpha(image)
    assert trimmed.size == (30, 30)
    assert exporter.fit(Image.new("RGBA", (1024, 512)), 512).size == (512, 256)


def test_pilot_ledgers_name_a_kept_lane_for_every_shipped_asset():
    jobs = []
    for name in ("PILOT-ROUND-1.yaml", "PILOT-ROUND-1-TEXTURES.yaml"):
        data = yaml.safe_load((ROOT / "projects/bespoke-abode/art" / name).read_text())
        for subject in data["subjects"]:
            assert subject.get("keep_lane") in subject["art"], subject["key"]
            assert subject.get("asset", "").startswith(("items/", "surfaces/"))
        jobs.extend(exporter.export_jobs(data["subjects"], Path("/nonexistent")))
    assert len(jobs) == 18
