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


def test_manifest_lists_only_shipped_subjects_with_metadata(tmp_path):
    shipped = tmp_path / "public/bespoke-abode/items"
    shipped.mkdir(parents=True)
    (shipped / "goth-skull-stool.webp").write_bytes(b"x")
    surfaces = tmp_path / "public/bespoke-abode/surfaces"
    surfaces.mkdir(parents=True)
    (surfaces / "goth-stone-floor.webp").write_bytes(b"x")
    subjects = [
        {
            "key": "goth-skull-stool",
            "keep_lane": "zimage",
            "asset": "items/goth-skull-stool",
            "art": {"zimage": {"art_image_id": 7}},
            "abode": {
                "title": "Skull's Stool",
                "theme": "haunted",
                "category": "seating",
                "mount": "floor",
                "footprint": [1, 1],
                "symmetric": True,
                "glows": False,
                "surface": 0,
            },
        },
        {
            "key": "goth-unshipped",
            "keep_lane": "zimage",
            "asset": "items/goth-unshipped",
            "art": {"zimage": {"art_image_id": 8}},
            "abode": {"title": "x", "theme": "haunted", "mount": "wall"},
        },
        {
            "key": "texture-goth-stone-floor",
            "keep_lane": "krea2-texture",
            "asset": "surfaces/goth-stone-floor",
            "art": {"krea2-texture": {"art_image_id": 9}},
            "abode": {"title": "Goth Stone Floor", "theme": "haunted", "part": "floor"},
        },
    ]
    items, surfaces_rows = exporter.manifest_rows(subjects, tmp_path)
    assert [row["key"] for row in items] == ["goth-skull-stool"]
    assert items[0]["fit"] == 0.92 and items[0]["artImageId"] == 7
    assert surfaces_rows[0]["key"] == "goth-stone-floor"
    text = exporter.render_manifest(items, surfaces_rows)
    assert "title: 'Skull\\'s Stool'" in text
    assert "export const CATALOG_MANIFEST_ITEMS: AbodeItem[] = [" in text
    assert "part: 'floor'" in text
    empty = exporter.render_manifest([], [])
    assert "CATALOG_MANIFEST_ITEMS: AbodeItem[] = []" in empty


def test_catalog_ledgers_carry_game_metadata():
    for name in ("ITEMS", "WALL", "RUGS"):
        data = yaml.safe_load(
            (ROOT / f"projects/bespoke-abode/art/CATALOG-ROUND-1-{name}.yaml").read_text()
        )
        for subject in data["subjects"]:
            meta = subject["abode"]
            assert meta["theme"] in {"haunted", "villain", "opulent", "kawaii", "conventional", "treehouse"}
            assert meta["mount"] in {"floor", "surface", "wall", "rug"}
            assert len(meta["footprint"]) == 2


def test_dye_mask_separates_fabric_from_trim_regardless_of_shading():
    image = Image.new("RGBA", (60, 40), (0, 0, 0, 0))
    for x in range(40):
        for y in range(30):
            shade = 120 + (y * 3)
            image.putpixel((x, y), (20, shade, 40, 255))
    for x in range(40, 60):
        for y in range(30):
            image.putpixel((x, y), (200, 160, 40, 255))
    mask = exporter.dye_mask(image)
    assert mask.getpixel((5, 2))[:3] == (255, 0, 0)
    assert mask.getpixel((5, 28))[:3] == (255, 0, 0), "shadowed fabric stays main"
    assert mask.getpixel((50, 10))[:3] == (0, 255, 0), "gold trim is its own channel"
    assert mask.getpixel((5, 35))[3] == 0


def test_manifest_attaches_back_views_to_their_front(tmp_path):
    items_dir = tmp_path / "public/bespoke-abode/items"
    items_dir.mkdir(parents=True)
    for name in ("home-desk", "home-desk-back"):
        (items_dir / f"{name}.webp").write_bytes(b"x")
    meta = {"title": "Desk", "theme": "conventional", "mount": "floor", "footprint": [2, 1]}
    subjects = [
        {"key": "home-desk", "keep_lane": "z", "asset": "items/home-desk", "art": {"z": {"art_image_id": 1}}, "abode": meta},
        {
            "key": "home-desk-back",
            "keep_lane": "k",
            "asset": "items/home-desk-back",
            "art": {"k": {"art_image_id": 2}},
            "abode": {**meta, "back_of": "home-desk"},
        },
    ]
    items, _ = exporter.manifest_rows(subjects, tmp_path)
    assert [row["key"] for row in items] == ["home-desk"]
    assert items[0]["back"] == "/bespoke-abode/items/home-desk-back.webp"
    assert "back: '/bespoke-abode/items/home-desk-back.webp'" in exporter.render_manifest(items, [])


def test_icons_export_without_entering_the_manifest(tmp_path):
    subject = {
        "key": "ui-coin",
        "keep_lane": "z",
        "asset": "icons/coin",
        "art": {"z": {"art_image_id": 7}},
    }
    jobs = exporter.export_jobs([subject], tmp_path)
    assert [(key, kind) for key, _, kind, _ in jobs] == [("ui-coin", "icons")]
    assert jobs[0][3] == tmp_path / "public/bespoke-abode/icons/coin.webp"
    assert exporter.manifest_rows([subject], tmp_path) == ([], [])


def test_manifest_carries_trophy_reward_gate(tmp_path):
    items_dir = tmp_path / "public/bespoke-abode/items"
    items_dir.mkdir(parents=True)
    (items_dir / "trophy-gold.webp").write_bytes(b"x")
    subject = {
        "key": "trophy-gold",
        "keep_lane": "z",
        "asset": "items/trophy-gold",
        "art": {"z": {"art_image_id": 3}},
        "abode": {"title": "Gold", "theme": "conventional", "mount": "surface", "reward": "contest-gold"},
    }
    items, _ = exporter.manifest_rows([subject], tmp_path)
    assert items[0]["reward"] == "contest-gold"
    assert "reward: 'contest-gold'" in exporter.render_manifest(items, [])


def test_trim_drops_detached_specks_but_keeps_real_parts():
    from PIL import Image as PILImage, ImageDraw

    image = PILImage.new("RGBA", (200, 100), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 70, 90), fill=(200, 0, 0, 255))  # the piece
    draw.rectangle((100, 40, 140, 80), fill=(0, 200, 0, 255))  # a second real part
    draw.rectangle((185, 5, 188, 8), fill=(0, 0, 200, 255))  # a stray speck
    out = exporter.trim_alpha(image)
    assert out.size == (131, 81)


def test_island_labels_follow_four_connectivity():
    import numpy as np

    solid = np.array(
        [
            [1, 1, 0, 0, 1],
            [0, 1, 0, 1, 1],
            [0, 0, 0, 0, 0],
            [1, 0, 1, 1, 1],
            [1, 1, 1, 0, 1],
        ],
        dtype=bool,
    )
    labels = exporter._label_islands(solid)
    assert len(set(labels[solid].tolist())) == 3
    assert (labels[~solid] == -1).all()
    assert labels[0, 0] == labels[1, 1]
    assert labels[3, 0] == labels[3, 4] == labels[4, 4]


def test_textures_are_made_seamless():
    import numpy as np
    from PIL import Image as PILImage

    size = 128
    y, x = np.mgrid[0:size, 0:size]
    stripes = 120 + 60 * np.sin(x / 3.0)
    vignette = 1 - 0.5 * (((x - 64) ** 2 + (y - 64) ** 2) / 64**2)
    raw = np.clip(stripes * vignette, 0, 255).astype(np.uint8)
    image = PILImage.fromarray(np.stack([raw] * 3, axis=-1), "RGB")

    def wrap_gap(im):
        """The wrap seam relative to an ordinary neighbouring-pixel step inside the tile."""
        a = np.asarray(im, dtype=np.float32)
        seam = abs(a[:, 0] - a[:, -1]).mean() + abs(a[0] - a[-1]).mean()
        step = abs(a[:, 1:] - a[:, :-1]).mean() + abs(a[1:] - a[:-1]).mean()
        return seam / step

    def falloff(im):
        a = np.asarray(im, dtype=np.float32).mean(axis=2)
        return a[48:80, 48:80].mean() - a[:16, :16].mean()

    out = exporter.make_seamless(image, edge=size)
    assert out.size == (size, size)
    assert wrap_gap(image) > 2
    assert wrap_gap(out) < 1.6
    assert abs(falloff(out)) < abs(falloff(image)) / 3


def test_skipped_subjects_never_export_or_attach(tmp_path):
    items_dir = tmp_path / "public/bespoke-abode/items"
    items_dir.mkdir(parents=True)
    for name in ("desk", "desk-back"):
        (items_dir / f"{name}.webp").write_bytes(b"x")
    meta = {"title": "Desk", "theme": "haunted", "mount": "floor", "footprint": [2, 1]}
    front = {"key": "desk", "keep_lane": "z", "asset": "items/desk", "art": {"z": {"art_image_id": 1}}, "abode": meta}
    back = {
        "key": "desk-back",
        "keep_lane": "k",
        "asset": "items/desk-back",
        "art": {"k": {"art_image_id": 2}},
        "abode": {"back_of": "desk", "skip": "repainted"},
    }
    assert exporter.export_jobs([back], tmp_path, force=True) == []
    items, _ = exporter.manifest_rows([front, back], tmp_path)
    assert items[0]["back"] is None
