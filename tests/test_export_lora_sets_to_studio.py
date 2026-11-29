"""export_lora_sets_to_studio: a LORA-SETS.yaml spec reaches LoRA Studio exactly as build_lora_dataset built it."""
import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import export_lora_sets_to_studio as export  # noqa: E402

SPEC = {
    "base_model": "D:\\comfy\\comfy-fast\\models\\checkpoints\\Illustrious\\arthemyWesternArt_v30.safetensors",
    "output_dir": "D:\\comfy\\comfy-fast\\models\\Lora\\import",
    "characters": [
        {
            "key": "zuzu",
            "name": "Zuzu",
            "trigger": "zuzukoala",
            "class": "koala",
            "identity": ["anthro koala", "grey fur"],
            "images": [
                {"id": 10, "tags": ["front view", "full body"]},
                {"id": -10, "tags": ["mirrored view"]},
                {"id": 10, "crop": [0, 0, 1, 0.5], "tags": ["upper body"]},
            ],
        },
        {"key": "other", "trigger": "zkother", "class": "fox", "images": [{"id": 11, "tags": []}]},
    ],
}


def test_base_model_becomes_the_engine_relative_path():
    assert export.relative_base_model(SPEC["base_model"]) == "Illustrious/arthemyWesternArt_v30.safetensors"
    assert export.relative_base_model("D:/models/diffusion_models/flux1-dev.safetensors") == "flux1-dev.safetensors"


def test_draft_fields_carry_the_spec_identity():
    fields = export.draft_fields(SPEC, SPEC["characters"][0])
    assert fields["name"] == "Zuzu"
    assert fields["classWord"] == "koala"
    assert fields["identityTags"] == "anthro koala, grey fur"
    assert fields["baseModel"] == "Illustrious/arthemyWesternArt_v30.safetensors"


def test_only_limits_the_characters():
    assert [c["key"] for c, _ in export.plan(SPEC, REPO, only=["zuzu"])] == ["zuzu"]


def test_export_mirrors_crops_and_captions_each_image():
    from PIL import Image

    fetched, sent = [], []

    def fetch(image_id):
        fetched.append(image_id)
        image = Image.new("RGB", (40, 80), "white")
        image.putpixel((0, 0), (255, 0, 0))
        return image

    def send(trigger, fields, files):
        sent.append((trigger, fields, files))
        return 200, {"message": "ok"}

    results = export.export(SPEC, REPO, only=["zuzu"], fetch=fetch, send=send)

    assert results == [("zuzukoala", 200, "ok")]
    assert fetched == [10], "one fetch per ArtImage, reused for its mirror and crop"
    trigger, fields, files = sent[0]
    assert [name for name, _ in files] == ["001.png", "002.png", "003.png"]
    assert json.loads(fields["captions"]) == {
        "001.png": "front view, full body",
        "002.png": "mirrored view",
        "003.png": "upper body",
    }
    images = [Image.open(__import__("io").BytesIO(data)) for _, data in files]
    assert images[0].getpixel((0, 0)) == (255, 0, 0)
    assert images[1].getpixel((39, 0)) == (255, 0, 0), "negative id is mirrored"
    assert images[2].size == (40, 40), "crop keeps the top half"


def test_multipart_body_names_each_file():
    content_type, body = export.multipart({"captions": "{}"}, [("001.png", b"PNG")])
    boundary = content_type.split("boundary=", 1)[1]
    assert body.startswith(f"--{boundary}".encode())
    assert b'name="files"; filename="001.png"' in body
    assert body.rstrip().endswith(f"--{boundary}--".encode())


def test_pending_renders_fail_a_real_export(tmp_path):
    spec = {**SPEC, "characters": [{**SPEC["characters"][0], "images": [{"ledger": "L.yaml", "ledger_key": "k"}] * 10}]}
    (tmp_path / "L.yaml").write_text("subjects:\n- key: k\n  art: {}\n")
    with pytest.raises(ValueError):
        export.plan(spec, tmp_path)
    assert export.plan(spec, tmp_path, allow_pending=True)[0][1][0][1] is None
