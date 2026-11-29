#!/usr/bin/env python3
"""Put LoRA training sets into Kind Robots LoRA Studio (Admin > LoRA Studio).

Reads the same spec YAML as build_lora_dataset.py (trigger, class, identity tags, images by ArtImage id or
art-ledger cell, a negative id for a mirrored image, `crop` fractions for close-ups). For each character, it
fetches and renders every image exactly as the hand-run builder did, then uploads the set to

    POST /api/lora/training/datasets/<trigger>

which writes images/lora/<trigger>/NNN.png with a caption sidecar each, and attaches them to that trigger's
site LoRA. An adopted LoRA (the Zuzu cast, trained by hand 2026-10-11) gets back the dataset it was trained
on, so Retrain in LoRA Studio works; a trigger with no LoRA yet becomes a draft ready to train on the render
box. Re-running overwrites the same files.

Captions sent here are each image's own tags. LoRA Studio puts the trigger, class word and identity tags in
front of them at training time, so the final caption matches build_lora_dataset.caption().

Usage:
    KR_API_TOKEN=... python scripts/export_lora_sets_to_studio.py SPEC.yaml [--only KEY ...] [--dry-run]
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_lora_dataset as builder  # noqa: E402

CHECKPOINT_MARKERS = ("/checkpoints/", "/diffusion_models/", "/unet/")


def relative_base_model(path):
    """The engine-relative model path LoRA Studio stores, from a spec's absolute render-box path."""
    clean = str(path or "").replace("\\", "/")
    for marker in CHECKPOINT_MARKERS:
        if marker in clean:
            return clean.split(marker, 1)[1]
    return clean.rsplit("/", 1)[-1]


def draft_fields(spec, character):
    return {
        "name": character.get("name") or character["trigger"],
        "classWord": character.get("class") or "",
        "kind": "CHARACTER",
        "identityTags": ", ".join(character.get("identity") or []),
        "architecture": "SDXL",
        "baseModel": relative_base_model(spec.get("base_model")),
    }


def plan(spec, spec_dir, only=None, allow_pending=False):
    """[(character, [(file name, signed ArtImage id or None, crop, tags caption)])] for the chosen characters."""
    ledgers, out = {}, []
    for character in spec["characters"]:
        if only and character["key"] not in only:
            continue
        rows = []
        for n, image in enumerate(character["images"], start=1):
            try:
                image_id = builder.resolve_image_id(image, spec_dir, ledgers)
            except ValueError:
                if not allow_pending:
                    raise
                image_id = None
            rows.append((f"{n:03d}.png", image_id, image.get("crop"), ", ".join(image.get("tags") or [])))
        out.append((character, rows))
    return out


def multipart(fields, files):
    """A multipart/form-data body: text fields, then ("files", name, bytes) parts."""
    boundary = f"----lora-studio-{uuid.uuid4().hex}"
    body = io.BytesIO()
    for name, value in fields.items():
        body.write(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n".encode())
        body.write(str(value).encode("utf-8"))
        body.write(b"\r\n")
    for name, data in files:
        body.write(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"files\"; filename=\"{name}\"\r\n"
            "Content-Type: image/png\r\n\r\n".encode()
        )
        body.write(data)
        body.write(b"\r\n")
    body.write(f"--{boundary}--\r\n".encode())
    return f"multipart/form-data; boundary={boundary}", body.getvalue()


def upload(base_url, token, trigger, fields, files, timeout=600):
    content_type, body = multipart(fields, files)
    request = urllib.request.Request(
        f"{base_url}/api/lora/training/datasets/{trigger}", data=body, method="POST"
    )
    request.add_header("Content-Type", content_type)
    request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, json.loads(response.read().decode() or "{}")
    except urllib.error.HTTPError as error:
        try:
            return error.code, json.loads(error.read().decode() or "{}")
        except ValueError:
            return error.code, {}


def png_bytes(image):
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def export(spec, spec_dir, only=None, fetch=None, send=None):
    import enqueue_art_requests as enq

    core = enq.core
    fetch = fetch or (lambda image_id: enq._decode_data_url(enq.fetch_source_image(image_id)).convert("RGB"))
    send = send or (lambda trigger, fields, files: upload(core.KR_BASE_URL, core.KR_API_TOKEN, trigger, fields, files))
    results, cache = [], {}
    for character, rows in plan(spec, spec_dir, only):
        files, captions = [], {}
        for name, image_id, crop, tags in rows:
            if abs(image_id) not in cache:
                cache[abs(image_id)] = fetch(abs(image_id))
            files.append((name, png_bytes(builder.render(image_id, cache[abs(image_id)], crop))))
            captions[name] = tags
        fields = {**draft_fields(spec, character), "captions": json.dumps(captions)}
        status, response = send(character["trigger"], fields, files)
        results.append((character["trigger"], status, response.get("message") or ""))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("spec")
    parser.add_argument("--only", action="append", help="character key; repeatable")
    parser.add_argument("--dry-run", action="store_true", help="list what would be uploaded; fetch nothing")
    args = parser.parse_args(argv)
    spec_path = Path(args.spec)
    spec = yaml.safe_load(spec_path.read_text())
    problems = builder.validate(spec)
    if problems:
        for problem in problems:
            print("ERROR:", problem)
        return 1

    if args.dry_run:
        for character, rows in plan(spec, spec_path.parent, args.only, allow_pending=True):
            print(f"{character['trigger']}: {len(rows)} images -> images/lora/{character['trigger']}/")
            for name, image_id, crop, tags in rows:
                source = "PENDING render" if image_id is None else f"ArtImage {abs(image_id)}"
                flag = (" mirrored" if image_id and image_id < 0 else "") + (f" crop {crop}" if crop else "")
                print(f"  {name} {source}{flag}: {tags}")
        return 0

    import enqueue_art_requests as enq

    if not enq.core.KR_API_TOKEN:
        print("KR_API_TOKEN is required.", file=sys.stderr)
        return 2
    failed = 0
    for trigger, status, message in export(spec, spec_path.parent, args.only):
        ok = status == 200
        failed += 0 if ok else 1
        print(f"{'ok ' if ok else 'ERR'} {trigger}: HTTP {status} {message}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
