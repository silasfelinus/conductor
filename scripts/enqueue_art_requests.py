#!/usr/bin/env python3
"""Submit an A/B art ledger to Kind Robots ``POST /api/art/enqueue``.

WHY THIS EXISTS. ``consume_art_queue.py`` builds its own ComfyUI graphs and only
knows krea2, flux and flux2-klein; it even aliases ``sdxl`` to krea2. Kind Robots'
enqueue route already builds correct graphs for every lane it supports (SDXL /
Illustrious / Pony checkpoints with their family sampler profiles, Z-Image, ...),
so a ledger that wants to compare checkpoints sends requests there instead of
re-implementing those graphs here.

A ledger is YAML with ``lanes`` (engine + optional checkpoint + prompt style) and
``subjects`` (one prompt pair per subject). Every subject renders once per lane;
the returned ArtJob id is written back under ``subjects[].jobs[<lane>]`` so a
re-run never submits the same cell twice. See
projects/comic-creator/issues/zuzu-koala-assassin-01/ART-ROUND-3.yaml.

A subject may carry ``source_image_id`` (an ArtImage id), or ``source_url`` (a file the site already
serves, such as a shipped game asset with no ArtImage of its own). Kontext lanes need one:
the image is fetched and sent as ``sourceImageBase64``, so an approved design can be
re-posed (the 8-angle renders, comic-creator t-015). Kontext lanes may set ``steps``
and ``guidance``. Any lane or subject may set ``seed`` (the subject's wins).
``source_crop: [l, t, r, b]`` (fractions) cuts one figure out of a
turnaround sheet, ``source_flip: true`` mirrors it (a back view with the sword on the wrong
shoulder), ``source_margin: 0.2`` frames it with an even border (that fraction of the longer edge) in the
``source_matte`` colour or white, so Kontext keeps a tight-cropped sprite whole,
``source_pad: "16:9"`` pads it with white, centred, to that aspect (a portrait
cast pick placed into a widescreen scene; Kontext fills the margins), and
``reference_image_id`` (with optional ``reference_crop``) is
stitched to the LEFT of the source at the same height, so Kontext can dress the right
figure like the left one (the ImageStitch trick of Kind Robots' kontext/kombine route).
A ``wan`` or ``ltx`` lane makes image-to-video clips: ``source_image_id`` is the first frame,
``last_image_id`` (optional) the last, and the subject sets ``duration`` (seconds), ``loop`` and
``negative``; the lane sets ``fps`` and ``output_format`` (animated ``webp`` by default).
``source_from: <subject key>`` and ``last_from: <subject key>`` name another subject of the same
ledger instead of an image id, so a chain (still, Kontext edit, clips) can be written in one go.
The cell waits, without failing the run, until that subject's render is DONE; its ArtImage id is
then written into ``source_image_id`` / ``last_image_id`` and the cell submits as usual.
``mask_box: [l, t, r, b]`` (fractions of the composed source) makes the edit masked: only that box may
change, and the job goes to ``/api/comfy/kontext/enqueue`` with a generated mask (white = change).
``entity_art: {type: facet, id: N}`` (optional ``field``, default ``imagePath``) sends the enqueue
route's ``entityArt``, so the finished image attaches to that record on completion.

Usage:
    python scripts/enqueue_art_requests.py LEDGER            # dry run, print requests
    python scripts/enqueue_art_requests.py LEDGER --live     # submit missing cells
    python scripts/enqueue_art_requests.py LEDGER --status   # record job status + ArtImage ids
    python scripts/enqueue_art_requests.py LEDGER --wait     # poll until every job finishes

Environment: KR_API_TOKEN (required for --live/--status/--wait), KR_BASE_URL.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

import yaml

try:
    from scripts import consume_art_queue_core as core
    from scripts.art_ledger_authoring import ledger_problems
    from scripts.prom_canon_art_anatomy import missing_canon_traits
    from scripts.art_request_key import ledger_cell_key
    from scripts.check_art_prompts_live_contract import run_contract
    from scripts.repair_negation_art_prompts import violations
except ImportError:  # pragma: no cover - direct script execution
    import consume_art_queue_core as core
    from art_ledger_authoring import ledger_problems
    from prom_canon_art_anatomy import missing_canon_traits
    from art_request_key import ledger_cell_key
    from check_art_prompts_live_contract import run_contract
    from repair_negation_art_prompts import violations

TERMINAL_STATUSES = {"DONE", "FAILED", "CANCELLED"}
REPO_ROOT = Path(__file__).resolve().parent.parent


# libyaml's CSafeLoader returns the same objects as SafeLoader for Conductor's
# roadmaps/ledgers about 10x faster; fall back when PyYAML lacks libyaml.
_SAFE_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _safe_load(stream):
    return yaml.load(stream, Loader=_SAFE_LOADER)


def ledger_relpath(path):
    """A ledger's path relative to the repo root (POSIX), the stable part of its request keys."""
    resolved = Path(path).resolve()
    try:
        return resolved.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return Path(path).as_posix()
VIDEO_ENGINES = ("wan", "ltx")
# Engines that take the subject's source_image_id as an input image. sdxl-img2img
# (zuzu-shifting-lands t-029) repaints an approved render on the house checkpoint, so
# the cast and style hold while the scene changes; Kontext swaps in Flux.
SOURCE_ENGINES = ("kontext", "sdxl-img2img", "sdxl-targeted", *VIDEO_ENGINES)
SDXL_ENGINES = ("comfy", "sdxl-img2img")


def compose_prompt(lane, subject):
    """The prompt string one lane sends for one subject."""
    style = str(lane.get("prompt") or "prose").strip().lower()
    base = subject.get("prompt_tags") if style == "tags" else subject.get("prompt_prose")
    base = base or subject.get("prompt_prose") or ""
    parts = [" ".join(str(p).split()) for p in (lane.get("prefix"), base, lane.get("suffix")) if p]
    parts = [p for p in parts if p]
    # A part ending in "." joined with ", " reads "fur., hand-painted". Kind Robots'
    # COMFY workflow builder writes that seam as "fur, hand-painted", so the job's
    # promptString no longer matches its encoder text and the claim-time provenance
    # check fails the job (13 Shifting Lands traveler jobs, 2026-11-12). Trim the
    # trailing full stop or separator from every part but the last before joining.
    trimmed = [p.rstrip(" .,;") or p for p in parts[:-1]] + parts[-1:]
    return ", ".join(trimmed)


CAST_LORA_DIR = Path(__file__).resolve().parent.parent / "projects" / "comic-creator" / "cast-loras"
_cast_cache = {}


def load_cast_loras(series):
    """The series' character LoRA list (projects/comic-creator/cast-loras/<series>.yaml), or None."""
    if not series:
        return None
    if series not in _cast_cache:
        path = CAST_LORA_DIR / f"{series}.yaml"
        _cast_cache[series] = _safe_load(path.read_text()) if path.is_file() else None
    return _cast_cache[series]


def _mentions(text, term):
    term = str(term).strip().lower()
    return bool(term) and re.search(rf"(^|[^a-z0-9]){re.escape(term)}($|[^a-z0-9])", text) is not None


def select_cast_loras(cast, text):
    """The character LoRAs whose character ``text`` names, as ledger ``loras`` entries.

    Mirrors Kind Robots' selectComicCastLoras (utils/comicLanes.ts): a whole-word hit on the trigger or a match
    term; one character at its strength, two or more at ``shared_scale`` of theirs, at most ``max_per_render``.
    A character marked ``stacks: false`` fuses with any second LoRA (zuzu-gamebook ROUND-12), so a render that names
    it alongside another character gets none: the prompt carries the scene, as it did before the LoRAs.
    """
    haystack = str(text or "").lower()
    if not cast or not haystack.strip():
        return []
    hits = [
        entry
        for entry in cast.get("cast") or []
        if any(_mentions(haystack, term) for term in [entry.get("trigger"), *(entry.get("match") or [])] if term)
    ][: int(cast.get("max_per_render", 4))]
    if len(hits) > 1 and any(entry.get("stacks") is False for entry in hits):
        return []
    scale = float(cast.get("shared_scale", 0.75)) if len(hits) > 1 else 1.0
    return [
        {"resource_id": int(entry["resource_id"]), "strength": round(float(entry.get("strength", 0.8)) * scale, 2)}
        for entry in hits
    ]


def cast_loras_for(ledger, lane, subject):
    """Default character LoRAs for a comfy cell of a series ledger (comic-creator t-016), or None."""
    cast = load_cast_loras(ledger.get("series"))
    if not cast:
        return None
    prefixes = tuple(cast.get("lane_checkpoint_prefixes") or ())
    if prefixes and not str(lane.get("checkpoint") or "").startswith(prefixes):
        return None
    text = ", ".join(str(subject.get(key) or "") for key in ("prompt_tags", "prompt_prose"))
    return select_cast_loras(cast, text) or None


def build_video_fields(lane, subject, first_image, last_image=None):
    """The image-to-video fields of a WAN or LTX cell (zuzu-pinball t-019).

    The subject's ``source_image_id`` is the first frame and its optional
    ``last_image_id`` the last, so a clip animates between two approved poses.
    The lane carries ``fps`` and ``output_format`` (animated ``webp`` unless
    set); the subject ``duration`` (seconds), ``loop`` and ``negative``.
    """
    if not first_image:
        raise ValueError(f"{subject.get('key')}: a video lane needs the subject's source_image_id")
    if subject.get("duration") is None:
        raise ValueError(f"{subject.get('key')}: a video cell needs a duration in seconds")
    fields = {
        "firstImageBase64": first_image,
        "fps": int(lane.get("fps", 16)),
        "durationSeconds": float(subject["duration"]),
        "loop": bool(subject.get("loop", False)),
        "outputFormat": str(lane.get("output_format", "webp")),
        # Kind Robots wants the negative stated, even when empty.
        "negativePrompt": " ".join(str(subject.get("negative") or lane.get("negative") or "").split()),
    }
    if last_image:
        fields["secondImageBase64"] = last_image
    if lane["engine"] == "ltx":
        fields["renderScale"] = float(lane.get("render_scale", 1))
    for field in ("steps", "cfg"):
        if lane.get(field):
            fields[field] = lane[field]
    return fields



def cell_request_key(ledger_relpath, ledger, lane, subject):
    """Preserve Conductor idempotency while routing Advert Studio hero candidates.

    Kind Robots advert sync recognizes only advert-studio:<slot>@<nonce>
    request keys. The render digest supplies a stable, prompt-sensitive nonce.
    """
    key = ledger_cell_key(ledger_relpath, lane, subject)
    slot = subject.get("advert_slot")
    if slot is None:
        return key
    if ledger.get("project_slug") != "adverts" or not re.fullmatch(
        r"adverts/[a-z0-9][a-z0-9-]*/(hero|card-[123])", str(slot)
    ):
        raise ValueError(f"Invalid Advert Studio art slot: {slot}")
    return f"advert-studio:{slot}@{key.rsplit('=', 1)[-1]}"


def build_request(ledger, lane, subject, source_image=None, last_image=None):
    """The /api/art/enqueue body for one (subject, lane) cell.

    ``source_image`` is the data URL of the subject's ``source_image_id``; a
    Kontext lane sends it as the image to edit, a video lane as the first frame
    (with ``last_image``, the subject's ``last_image_id``, as the last).
    """
    if lane["engine"] == "sdxl-targeted":
        raise ValueError("Use build_targeted_request for the SDXL region-targeted editing API")
    width, height = core.parse_size(subject.get("size"))
    body = {
        "engine": lane["engine"],
        "promptString": compose_prompt(lane, subject),
        "width": width,
        "height": height,
        "isPublic": bool(ledger.get("is_public", False)),
        "isMature": bool(ledger.get("is_mature", False)),
    }
    # Priority is a queue scheduling hint, not a claim of rendering or delivery.
    # Subject overrides allow urgent repair cells without resubmitting a whole
    # style comparison. Preserve each accepted ArtJob's recorded ID on retry.
    priority = subject.get("priority", ledger.get("priority"))
    if priority is not None:
        priority = int(priority)
        if priority < 0 or priority > 1000:
            raise ValueError("Art ledger priority must be between 0 and 1000")
        body["priority"] = priority
    if lane.get("checkpoint"):
        body["checkpoint"] = lane["checkpoint"]
    if lane["engine"] == "krea2":
        # The normal Krea 2 lane stays prompt-only unless the subject supplies
        # an existing ArtImage. This edit path must not silently drop the source.
        if (subject.get("source_image_id") or subject.get("source_url")) and not source_image:
            raise ValueError(f"{subject.get('key')}: Krea img2img requires the source_image_id bytes")
        if source_image:
            body["sourceImageBase64"] = source_image
            denoise = subject.get("denoise", lane.get("denoise", 0.65))
            body["denoise"] = float(denoise)
        for field in ("steps", "cfg", "sampler", "scheduler"):
            if lane.get(field) is not None:
                body[field] = lane[field]
    if lane["engine"] in SDXL_ENGINES:
        # Optional per-lane overrides (a checkpoint author's recommended settings).
        # Absent, Kind Robots applies the checkpoint family's sampler profile. The
        # scheduler always stays the profile's: enqueue does not forward one for comfy.
        for field in ("steps", "cfg", "sampler"):
            if lane.get(field):
                body[field] = lane[field]
    if lane["engine"] == "kontext":
        if not source_image:
            raise ValueError(f"{subject.get('key')}: a kontext lane needs the subject's source_image_id")
        body["sourceImageBase64"] = source_image
        for field in ("steps", "guidance"):
            if lane.get(field):
                body[field] = lane[field]
    if lane["engine"] == "sdxl-img2img":
        if not source_image:
            raise ValueError(f"{subject.get('key')}: an sdxl-img2img lane needs the subject's source_image_id")
        body["sourceImageBase64"] = source_image
        # How far the render may leave its source (subject first, then lane): low keeps
        # the cast and layout, high lets the scene change.
        denoise = subject.get("denoise", lane.get("denoise"))
        if denoise is not None:
            body["denoise"] = float(denoise)
    if lane["engine"] in VIDEO_ENGINES:
        body.update(build_video_fields(lane, subject, source_image, last_image))
    # Kind Robots LoRA resources (comic-creator t-016): subject first, then lane. The enqueue route resolves the
    # resource ids to files and appends each LoRA's trigger words itself.
    loras = subject.get("loras", lane.get("loras"))
    if loras is None and lane["engine"] in SDXL_ENGINES and ledger.get("cast_loras", True) is not False:
        loras = cast_loras_for(ledger, lane, subject)
    if lane["engine"] in SDXL_ENGINES and loras:
        body["loras"] = [
            {"resourceId": int(lora["resource_id"]), "strength": float(lora.get("strength", 0.8))} for lora in loras
        ]
    if lane["engine"] in (*SDXL_ENGINES, "krea2") and subject.get("negative"):
        body["negativePrompt"] = " ".join(str(subject["negative"]).split())
    for field, key in (("projectSlug", "project_slug"), ("designer", "designer")):
        if ledger.get(key):
            body[field] = ledger[key]
    # A fixed seed (subject first, then lane) makes a cell reproducible: the
    # sprite bake-off (zuzu-showdown t-007) holds one seed across every frame.
    seed = subject.get("seed", lane.get("seed"))
    if seed is not None:
        body["seed"] = int(seed)
    entity_art = build_entity_art(subject)
    if entity_art:
        if lane["engine"] in SOURCE_ENGINES or (lane["engine"] == "krea2" and source_image):
            raise ValueError(f"{subject.get('key')}: entity_art recreates from a prompt; use a prompt-only lane")
        body["entityArt"] = entity_art
    return body


ENTITY_ART_TYPES = ("bot", "dream", "character", "scenario", "reward", "facet", "project", "achievement", "resource")


def build_entity_art(subject):
    """``entity_art: {type, id, field}`` on a subject -> the enqueue route's ``entityArt``.

    Kind Robots attaches the finished image to that record on completion
    (applyEntityArtCompletion), so a Facet ledger cell lands on Facet.imagePath with
    no second pass; the prior image, if any, is archived rather than overwritten.
    The route composes the record's own context and house style tail onto the prompt.
    """
    spec = subject.get("entity_art")
    if not spec:
        return None
    kind = str(spec.get("type") or "").strip().lower()
    entity_id = spec.get("id")
    if kind not in ENTITY_ART_TYPES or not isinstance(entity_id, int) or entity_id <= 0:
        raise ValueError(f"{subject.get('key')}: entity_art needs a known type and a positive integer id")
    return {
        "entityType": kind,
        "entityId": entity_id,
        "field": str(spec.get("field") or "imagePath"),
        "preserveOriginal": True,
        "mode": "recreate",
    }


# The engine Kind Robots' claim-time gate judges a lane as, when that differs from the lane's
# own name. Claim reads the engine off the ComfyUI graph (inferQueuedArtEngine): a Kontext
# graph carries FluxGuidance, so it is judged as "flux" and gets the caption-engine rules
# (frame-noun, art-direction jargon). /api/art/enqueue judges it as "kontext", skips those
# rules and only warns anyway, so a preflight that sent "kontext" passed prompts claim then
# failed: rainbow B02 "keep the whole creature inside the frame", ArtJobs 77110-77113 and
# their requeue 77216-77219 (2026-11-24/25 PT).
CLAIM_GATE_ENGINE = {"kontext": "flux"}


def contract_rows(cells):
    """What Kind Robots' claim-time contract judges for each cell: the prompt and the engine settings."""
    return [
        {"id": i, "prompt": compose_prompt(lane, subject),
         "engine": CLAIM_GATE_ENGINE.get(lane.get("engine"), lane.get("engine")),
         "steps": lane.get("steps"), "cfg": lane.get("cfg")}
        for i, (subject, lane) in enumerate(cells)
    ]


def contract_rules(cells, live=None):
    """The contract rules each cell's prompt breaks, in cell order.

    The Python mirror covers only the negation rules, so on 2026-10-20 weird-humboldt
    ck-grove went out twice with "rising out of frame" and failed [frame-noun] at claim
    (ArtJobs 40921, 40923, 40962; the rule is engine-specific, so the engine rides along).
    When a kind_robots checkout sits beside this repo its real artPromptContract.ts runs
    too; without one the mirror is all there is."""
    cells = list(cells)
    rows = contract_rows(cells)
    rules = [
        list(violations(row["prompt"])) + missing_canon_traits(subject, row["prompt"])
        for row, (subject, _lane) in zip(rows, cells)
    ]
    if not rows:
        return rules
    results = (live or run_contract)(rows)
    if results is None:
        print("  (kind_robots contract unavailable here: checked the negation rules only)", file=sys.stderr)
        return rules
    for result in results:
        for violation in result.get("violations") or []:
            if violation.get("rule") not in rules[result["id"]]:
                rules[result["id"]].append(violation.get("rule"))
    return rules


def iter_cells(ledger, lane_filter=None, subject_filter=None):
    lanes = ledger.get("lanes") or []
    for subject in ledger.get("subjects") or []:
        if subject_filter and subject.get("key") not in subject_filter:
            continue
        for lane in lanes:
            if lane_filter and lane.get("key") not in lane_filter:
                continue
            # A subject that names its lane renders there only, so one ledger can mix lanes
            # (the zuzu-gamebook rerolls: house txt2img and Kontext restages side by side).
            if subject.get("lane") and subject["lane"] != lane.get("key"):
                continue
            yield subject, lane


CHAIN_FIELDS = (("source_from", "source_image_id"), ("last_from", "last_image_id"))


def link_chain(ledger):
    """Fill image ids from the finished renders that ``source_from`` / ``last_from`` name.

    Returns how many ids were filled. An unknown key raises, because that cell could never submit.
    """
    subjects = {s.get("key"): s for s in ledger.get("subjects") or [] if isinstance(s, dict)}
    filled = 0
    for subject in subjects.values():
        for name_field, id_field in CHAIN_FIELDS:
            name = subject.get(name_field)
            if not name or subject.get(id_field):
                continue
            if name not in subjects:
                raise ValueError(f"{subject.get('key')}: {name_field} names unknown subject {name!r}")
            for art in (subjects[name].get("art") or {}).values():
                if str((art or {}).get("status") or "").upper() == "DONE" and art.get("art_image_id"):
                    subject[id_field] = art["art_image_id"]
                    filled += 1
                    break
    return filled


def is_waiting(subject):
    """True while a render this subject starts from or ends on is not finished yet."""
    return any(subject.get(name) and not subject.get(image_id) for name, image_id in CHAIN_FIELDS)


def split_header(text):
    """Leading comment block, kept verbatim when the ledger is rewritten."""
    lines = text.splitlines(keepends=True)
    header = []
    for line in lines:
        if line.startswith("#") or not line.strip():
            header.append(line)
        else:
            break
    return "".join(header)


def load_ledger(path):
    text = Path(path).read_text()
    return split_header(text), _safe_load(text) or {}


def save_ledger(path, header, ledger):
    Path(path).write_text(
        header + yaml.safe_dump(ledger, sort_keys=False, width=110, allow_unicode=True)
    )


def job_id_of(subject, lane_key):
    return (subject.get("jobs") or {}).get(lane_key)


def fetch_source_image(image_id):
    """An ArtImage as a data URL, for a Kontext lane's sourceImageBase64.

    A subject's ``source_url`` arrives here as a string: an already-shipped file (a site path such
    as ``/rainbow-princess-art/bosses/b01-phase1.webp`` or a full URL), fetched as it is served.
    """
    import base64
    import urllib.request

    if isinstance(image_id, str) and (image_id.startswith("/") or image_id.startswith("http")):
        url = image_id if image_id.startswith("http") else core.KR_BASE_URL.rstrip("/") + image_id
        with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as response:
            raw = response.read()
            mime = response.headers.get_content_type() or "image/png"
        return f"data:{mime};base64," + base64.b64encode(raw).decode()

    status, resp = core.http_json("GET", f"{core.KR_BASE_URL}/api/art/image/{image_id}", None, timeout=60)
    data = resp.get("data", resp) if isinstance(resp, dict) else {}
    path = data.get("imagePath") if isinstance(data, dict) else None
    if status == 200 and isinstance(data, dict) and data and not path:
        # A finished render whose media-share offload has not run yet (e.g. the
        # share was full, 2026-12-06/07) keeps its bytes in the database. The
        # file route serves those inline bytes as well as offloaded files.
        path = f"/api/art/images/{image_id}/file"
    if status != 200 or not path:
        raise RuntimeError(f"ArtImage {image_id}: HTTP {status}, no imagePath")
    url = path if path.startswith("http") else core.KR_BASE_URL.rstrip("/") + path
    # Private and mature files need an authorized viewer (kind_robots#3235); without the token they 404.
    request = urllib.request.Request(url)
    if core.KR_API_TOKEN:
        request.add_header("Authorization", f"Bearer {core.KR_API_TOKEN}")
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
        mime = response.headers.get_content_type() or "image/png"
    return f"data:{mime};base64," + base64.b64encode(raw).decode()


def _decode_data_url(data_url):
    import base64
    import io

    from PIL import Image

    raw = base64.b64decode(data_url.split(",", 1)[1])
    return Image.open(io.BytesIO(raw)).convert("RGB")


def _crop(image, box):
    """Crop by fractions [left, top, right, bottom] of the image size."""
    if not box:
        return image
    left, top, right, bottom = (float(v) for v in box)
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError(f"crop {box} must be fractions with left < right and top < bottom")
    w, h = image.size
    return image.crop((round(left * w), round(top * h), round(right * w), round(bottom * h)))


def pad_to_aspect(image, aspect):
    """Pad ``image`` with white, centred, to ``aspect`` ("W:H"). Never crops; already-matching images pass through."""
    from PIL import Image

    try:
        aw, ah = (float(v) for v in str(aspect).split(":"))
    except ValueError:
        raise ValueError(f"source_pad {aspect!r} must look like '16:9'") from None
    if aw <= 0 or ah <= 0:
        raise ValueError(f"source_pad {aspect!r} must look like '16:9'")
    w, h = image.size
    target = aw / ah
    if abs(w / h - target) < 1e-3:
        return image
    if w / h < target:
        size = (round(h * target), h)
    else:
        size = (w, round(w / target))
    canvas = Image.new("RGB", size, "white")
    canvas.paste(image, ((size[0] - w) // 2, (size[1] - h) // 2))
    return canvas


def stitch_images(reference, source):
    """Reference on the left, source on the right, both scaled to the source's height."""
    from PIL import Image

    height = source.height
    width = round(reference.width * height / reference.height)
    reference = reference.resize((width, height), Image.LANCZOS)
    canvas = Image.new("RGB", (width + source.width, height), "white")
    canvas.paste(reference, (0, 0))
    canvas.paste(source, (width, 0))
    return canvas


def compose_source(subject, fetch):
    """The sourceImageBase64 for one subject: its source image, cropped and stitched as asked.

    ``fetch(image_id)`` returns a data URL. A plain source passes through untouched, so
    PIL is only needed when a subject crops or stitches.
    """
    source = fetch(subject.get("source_image_id") or subject["source_url"])
    crop, reference_id = subject.get("source_crop"), subject.get("reference_image_id")
    flip = bool(subject.get("source_flip"))
    pad = subject.get("source_pad")
    # A shipped sprite is small and transparent: ``source_matte`` flattens it onto a solid colour
    # (a chroma key the exporter removes again) and ``source_min_edge`` upscales it so Kontext has
    # enough pixels to redraw (Rainbow doodle set, 2026-11-02).
    matte, min_edge = subject.get("source_matte"), subject.get("source_min_edge")
    # ``source_margin`` (a fraction of the longer edge) surrounds a tight-cropped sprite with an even
    # border of the matte colour (white without one). Without it Kontext fills the frame and crops the
    # creature: about two dozen of the 93 Rainbow doodle cells came back zoomed in (DOODLE-SET-1-REVIEW.yaml).
    margin = float(subject.get("source_margin") or 0)
    if not crop and not reference_id and not flip and not pad and not matte and not min_edge and not margin:
        return source
    import base64
    import io

    if matte:
        from PIL import Image

        raw = base64.b64decode(source.split(",", 1)[1])
        rgba = Image.open(io.BytesIO(raw)).convert("RGBA")
        flat = Image.new("RGB", rgba.size, matte)
        flat.paste(rgba, mask=rgba.split()[3])
        image = _crop(flat, crop)
    else:
        image = _crop(_decode_data_url(source), crop)
    if min_edge and min(image.size) < int(min_edge):
        from PIL import Image

        scale = int(min_edge) / min(image.size)
        image = image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)
    if margin:
        from PIL import Image

        border = round(max(image.size) * margin)
        framed = Image.new("RGB", (image.width + 2 * border, image.height + 2 * border), matte or "white")
        framed.paste(image.convert("RGB"), (border, border))
        image = framed
    if flip:
        from PIL import ImageOps

        image = ImageOps.mirror(image)
    if pad:
        image = pad_to_aspect(image, pad)
    if reference_id:
        reference = _crop(_decode_data_url(fetch(reference_id)), subject.get("reference_crop"))
        image = stitch_images(reference, image)
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def make_mask(source, box):
    """A PNG data URL the size of ``source``: white inside ``box`` (fractions), black elsewhere.

    ``box`` may also be a list of boxes, for an edit that touches two places (moving a holster).
    """
    import base64
    import io

    from PIL import Image, ImageDraw

    width, height = _decode_data_url(source).size
    boxes = box if box and isinstance(box[0], (list, tuple)) else [box]
    mask = Image.new("RGB", (width, height), "black")
    draw = ImageDraw.Draw(mask)
    for one in boxes:
        left, top, right, bottom = (float(v) for v in one)
        if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
            raise ValueError(f"mask_box {one} must be fractions with left < right and top < bottom")
        draw.rectangle(
            (round(left * width), round(top * height), round(right * width) - 1, round(bottom * height) - 1),
            fill="white",
        )
    buffer = io.BytesIO()
    mask.save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def build_masked_request(ledger, lane, subject, source_image, mask):
    """The /api/comfy/kontext/enqueue body for a masked Kontext edit."""
    width, height = core.parse_size(subject.get("size"))
    body = {
        "prompt": compose_prompt(lane, subject),
        "imageData": source_image,
        "maskData": mask,
        "width": width,
        "height": height,
        "isPublic": bool(ledger.get("is_public", False)),
        "isMature": bool(ledger.get("is_mature", False)),
    }
    for field in ("steps", "guidance"):
        if lane.get(field):
            body[field] = lane[field]
    # A masked edit may keep part of the source inside the mask (serendipity t-053: mouth shapes
    # that must keep the portrait's lip color). The Kontext route already takes denoise.
    denoise = subject.get("denoise", lane.get("denoise"))
    if denoise is not None:
        denoise = float(denoise)
        if not 0.3 <= denoise <= 1:
            raise ValueError(f"{subject.get('key')}: masked denoise must be between 0.3 and 1")
        body["denoise"] = denoise
    if ledger.get("designer"):
        body["designer"] = ledger["designer"]
    # The Kontext route defaults to priority 5, so a ledger's priority must ride along
    # or a masked edit waits behind the whole backlog.
    priority = subject.get("priority", ledger.get("priority"))
    if priority is not None:
        priority = int(priority)
        if priority < 0 or priority > 1000:
            raise ValueError("Art ledger priority must be between 0 and 1000")
        body["priority"] = priority
    return body


def build_targeted_request(ledger, lane, subject, source_image):
    """Reusable region/bleed API payload. No mask rendering in Conductor."""
    if not source_image or not subject.get("source_image_id"):
        raise ValueError(f"{subject.get('key')}: targeted SDXL requires real ArtImage source bytes")
    if ledger.get("is_public") is True or subject.get("entity_art") or subject.get("target_path"):
        raise ValueError("Targeted correction must stay private and cannot auto-link entity/Classic art")
    targets = subject.get("targets")
    if not isinstance(targets, list) or not targets or len(targets) > 12:
        raise ValueError(f"{subject.get('key')}: provide 1-12 explicit box/polygon targets")
    for target in targets:
        if target.get("type") == "box":
            box = target.get("box")
            if not isinstance(box, (list, tuple)) or len(box) != 4:
                raise ValueError("target box must have four coordinates")
            l, t, r, b = (float(v) for v in box)
            if not (0 <= l < r <= 1 and 0 <= t < b <= 1):
                raise ValueError("target box must be valid normalized fractions")
        elif target.get("type") == "polygon":
            pts = target.get("points")
            if not isinstance(pts, list) or len(pts) < 3:
                raise ValueError("target polygon needs at least three points")
        else:
            raise ValueError("target type must be box or polygon")
    body = {
        "engine": "sdxl",
        "imageData": source_image,
        "prompt": compose_prompt(lane, subject),
        "inpaintEncoding": subject.get(
            "inpaint_encoding", lane.get("inpaint_encoding", "source-preserving")
        ),
        "targets": targets,
        "mode": subject.get("mode", lane.get("mode", "crop")),
        "bleedPx": subject.get("bleed_px", lane.get("bleed_px", 12)),
        "featherPx": subject.get("feather_px", lane.get("feather_px", 8)),
        "contextPx": subject.get("context_px", lane.get("context_px", 128)),
        "steps": subject.get("steps", lane.get("steps", 8)),
        "cfg": subject.get("cfg", lane.get("cfg", 2)),
        "denoise": subject.get("denoise", lane.get("denoise", 0.70)),
        "checkpoint": subject.get("checkpoint", lane.get("checkpoint")),
        "seed": int(subject.get("seed", lane.get("seed", 932821))),
        "isPublic": False,
        "isMature": bool(ledger.get("is_mature", False)),
        "projectSlug": ledger.get("project_slug"),
        "priority": subject.get("priority", ledger.get("priority", 85)),
    }
    if subject.get("negative"):
        body["negativePrompt"] = str(subject["negative"])
    if ledger.get("designer"):
        body["designer"] = ledger["designer"]
    if not body["checkpoint"]:
        raise ValueError("SDXL targeted edits require an explicit checkpoint path")
    return body


def request_url(body):
    """Masked Kontext edits use the Kontext queue route; everything else the art enqueue route."""
    if body.get("engine") == "sdxl" and body.get("targets"):
        route = "/api/art/inpaint-targets"
    else:
        route = "/api/comfy/kontext/enqueue" if "maskData" in body else "/api/art/enqueue"
    return f"{core.KR_BASE_URL}{route}"


def verify_masked_vae_preview(body, post):
    """Prove the live private route understands masked VAE *before* creating an ArtJob.

    The preview-only endpoint returns the actual mask PNGs without billing or
    queue mutation. A stale deployment may silently ignore an unknown field;
    never submit the paid render until the server explicitly echoes the mode.
    """
    import base64
    import io

    from PIL import Image, ImageChops

    if body.get("inpaintEncoding") != "masked-vae":
        raise ValueError("masked-VAE preflight requires the opt-in encoder")
    status, response = post({**body, "previewOnly": True})
    data = response.get("data") if isinstance(response, dict) else None
    if (
        status != 200 or not isinstance(data, dict)
        or data.get("previewOnly") is not True
        or data.get("inpaintEncoding") != "masked-vae"
        or data.get("mode") != body.get("mode")
    ):
        raise ValueError("live targeted API did not confirm previewOnly + masked-vae")

    def decode_png(field):
        value = data.get(field)
        if not isinstance(value, str) or not value.startswith("data:image/png;base64,"):
            raise ValueError("targeted preview missing its " + field + " PNG")
        raw = base64.b64decode(value.split(",", 1)[1], validate=True)
        image = Image.open(io.BytesIO(raw))
        image.load()
        return image.convert("RGB").getchannel("R")

    hard = decode_png("noiseMaskData")
    soft = decode_png("compositeMaskData")
    if hard.size != soft.size or not hard.getbbox() or not soft.getbbox():
        raise ValueError("targeted preview returned empty or mismatched mask data")
    if ImageChops.subtract(soft, hard).getbbox():
        raise ValueError("soft mask escapes the source-pixel-locked hard mask")
    bounds = data.get("crop") or {}
    try:
        x, y, width, height = (int(bounds[k]) for k in ("x", "y", "width", "height"))
        original_width, original_height = int(data["width"]), int(data["height"])
    except (KeyError, ValueError, TypeError) as exc:
        raise ValueError("targeted preview returned invalid crop metadata") from exc
    if (
        min(x, y) < 0 or min(width, height) <= 0
        or x + width > original_width or y + height > original_height
        or hard.width < width or hard.height < height
    ):
        raise ValueError("targeted preview crop/mask extends outside original image")
    if hard.getextrema()[1] < 128 or soft.getextrema()[1] < 128:
        raise ValueError("targeted preview contains no usable editable pixels")
    return {"crop": bounds, "mask_size": hard.size}


def submit(path, header, ledger, cells, post=None, fetch_source=None, live=None):
    """POST every cell that has no job id yet; write the id back after each one."""
    post = post or (lambda body: core.http_json("POST", request_url(body), body))
    fetch_source = fetch_source or fetch_source_image
    if link_chain(ledger):
        save_ledger(path, header, ledger)
    cells = [(subject, lane) for subject, lane in cells if not job_id_of(subject, lane["key"])]
    waiting = sum(1 for subject, _ in cells if is_waiting(subject))
    if waiting:
        print(f"  {waiting} cell(s) wait for an earlier render in this ledger")
        cells = [(subject, lane) for subject, lane in cells if not is_waiting(subject)]
    broken = contract_rules(cells, live)
    # A template-filled ledger passes the contract sentence by sentence and still describes
    # nothing: 2026-11-02, 192 Slime City cards (#6951) rendered as interchangeable faction
    # posters. Judged across the whole ledger; see scripts/art_ledger_authoring.py.
    authoring = {}
    for key, rule, _ in ledger_problems(ledger, only_unsubmitted=False):
        authoring.setdefault(key, []).append(rule)
    broken = [rules + authoring.get(subject.get("key"), []) for (subject, _), rules in zip(cells, broken)]
    fetched = {}

    def fetch(image_id):
        if image_id not in fetched:
            fetched[image_id] = fetch_source(image_id)
        return fetched[image_id]

    submitted, failures = 0, 0
    for (subject, lane), rules in zip(cells, broken):
        # Kind Robots validates the prompt contract at claim time, so a rejected
        # prompt still gets a job id and the cell is never resubmitted: on
        # 2026-10-10 all 16 zuzu-showdown portraits (ArtJobs 35176-35191) failed
        # on ", no text." Refuse it here, where the ledger can still be fixed.
        if rules:
            failures += 1
            print(f"  FAILED {subject['key']} [{lane['key']}]: prompt contract {rules}", file=sys.stderr)
            continue
        source = last = None
        if (lane["engine"] in SOURCE_ENGINES or lane["engine"] == "krea2") and (
            subject.get("source_image_id") or subject.get("source_url")
        ):
            source = compose_source(subject, fetch)
        if lane["engine"] in VIDEO_ENGINES and subject.get("last_image_id"):
            # A loop's last frame is its first: when it names the same image, frame it the same way
            # (matte, margin, pad), or the clip's two ends would not match (Rainbow t-030 idle loops).
            last = (
                source
                if source
                and subject.get("last_image_id")
                in (subject.get("source_image_id"), subject.get("source_url"))
                else fetch(subject["last_image_id"])
            )
        if lane["engine"] == "sdxl-targeted":
            body = build_targeted_request(ledger, lane, subject, source)
        elif source and subject.get("mask_box"):
            body = build_masked_request(ledger, lane, subject, source, make_mask(source, subject["mask_box"]))
        else:
            body = build_request(ledger, lane, subject, source, last)
        # Names this cell to Kind Robots so a resubmit after a lost write-back (killed session,
        # cancelled run) returns the existing job instead of rendering again. See art_request_key.py.
        body["requestKey"] = cell_request_key(ledger_relpath(path), ledger, lane, subject)
        if lane["engine"] == "sdxl-targeted" and body.get("inpaintEncoding") == "masked-vae":
            try:
                verified = verify_masked_vae_preview(body, post)
            except (ValueError, OSError, RuntimeError) as exc:
                failures += 1
                print(
                    f"  FAILED {subject['key']} [{lane['key']}]: private masked-VAE preflight: {exc}",
                    file=sys.stderr,
                )
                continue
            print(
                f"  verified live masked-VAE preview for {subject['key']}: crop {verified['crop']}"
            )
        status, resp = post(body)
        job_id = ((resp or {}).get("data") or {}).get("jobId") if isinstance(resp, dict) else None
        if status in (200, 201) and job_id:
            subject.setdefault("jobs", {})[lane["key"]] = int(job_id)
            save_ledger(path, header, ledger)
            submitted += 1
            print(f"  queued job {job_id} for {subject['key']} [{lane['key']}]")
        else:
            failures += 1
            message = (resp or {}).get("message") if isinstance(resp, dict) else resp
            print(f"  FAILED {subject['key']} [{lane['key']}]: HTTP {status} {message}", file=sys.stderr)
    return submitted, failures


def _is_rejected(subject, art, lane_key, job_id):
    if str((art.get(lane_key) or {}).get("status") or "").upper() == "REJECTED":
        return True
    rejected = subject.get("rejected") or []
    if isinstance(rejected, dict):
        rejected = [v for value in rejected.values() for v in (value if isinstance(value, list) else [value])]
    return str(job_id) in {str(r) for r in rejected}


def is_settled(subject, lane_key):
    """A cell whose job already finished with an ArtImage recorded: nothing left to learn from Kind Robots."""
    art = (subject.get("art") or {}).get(lane_key) or {}
    return str(art.get("status") or "").upper() == "DONE" and bool(art.get("art_image_id"))


def refresh_status(path, header, ledger, get=None, full=False):
    """Record each job's status and ArtImage id under subjects[].art.

    Settled cells (DONE with an ArtImage id) are skipped unless ``full``. 2026-11-11 PT: the Auto
    Art ledger sweep re-fetched every job of every opted-in ledger, one GET each, and spent over an
    hour doing it while the ids it had just submitted waited for the checkpoint behind it. A run
    cancelled at its 150-minute timeout then lost them, and the next run rendered them again.
    """
    get = get or (lambda job_id: core.http_json("GET", f"{core.KR_BASE_URL}/api/art/queue/{job_id}"))
    counts = {}
    for subject in ledger.get("subjects") or []:
        for lane_key, job_id in (subject.get("jobs") or {}).items():
            if not job_id:
                continue
            if not full and is_settled(subject, lane_key):
                counts["DONE"] = counts.get("DONE", 0) + 1
                continue
            status, resp = get(job_id)
            job = (((resp or {}).get("data") or {}).get("job") or {}) if isinstance(resp, dict) else {}
            job_status = job.get("status") or f"HTTP{status}"
            counts[job_status] = counts.get(job_status, 0) + 1
            art = subject.setdefault("art", {})
            if _is_rejected(subject, art, lane_key, job_id):
                # A hand-set REJECTED lane (or a job id listed under `rejected:`) is a human
                # verdict; the job's own DONE result must not flip it back.
                continue
            if not job.get("status") and (art.get(lane_key) or {}).get("art_image_id"):
                # A failed lookup (a 502 from the relay) says nothing about the job. Keep the
                # recorded result rather than erasing a delivered ArtImage id.
                continue
            art[lane_key] = {"status": job_status, "art_image_id": job.get("artImageId")}
    save_ledger(path, header, ledger)
    return counts


PENDING_STATUSES = {"PENDING", "RUNNING"}


def wait_for_jobs(path, interval=120, max_wait=6 * 3600, get=None, sleep=None, clock=None, out=print):
    """Poll ``refresh_status`` until no job is PENDING or RUNNING.

    Exit codes: 0 when every job is DONE, 1 when any job FAILED or was CANCELLED, 2 on timeout.
    Prints a line only when the counts change, so a background watcher stays quiet.

    WHY. 2026-12-02 PT: a MONSTRIQUE convention-center render (ArtJob 80626) finished on Kind
    Robots while the session waiting on it had no signal; Silas noticed first, about an hour later.
    A finished job shows as DONE on Kind Robots straight away. The conductor crons that run every
    6 hours never record a ledger's job status, so a session that submits art should run this in
    the background and act on its exit.
    """
    sleep = sleep or time.sleep
    clock = clock or time.monotonic
    deadline = clock() + max_wait
    last = None
    while True:
        header, ledger = load_ledger(path)
        counts = refresh_status(path, header, ledger, get=get)
        line = ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "no jobs"
        if line != last:
            out(f"status: {line}")
            last = line
        # A failed lookup (HTTP502 from the relay) says nothing about the job: keep waiting.
        waiting = sum(v for k, v in counts.items() if k in PENDING_STATUSES or k.startswith("HTTP"))
        if not waiting:
            failed = sum(v for k, v in counts.items() if k != "DONE")
            return 1 if failed else 0
        if clock() >= deadline:
            out(f"timed out after {max_wait}s with {waiting} job(s) unfinished")
            return 2
        sleep(interval)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ledger")
    parser.add_argument("--live", action="store_true", help="submit cells that have no job id")
    parser.add_argument("--status", action="store_true", help="refresh job status and ArtImage ids")
    parser.add_argument("--full", action="store_true", help="with --status, re-check settled DONE cells too")
    parser.add_argument("--wait", action="store_true", help="poll status until no job is PENDING/RUNNING (exit 0 all DONE, 1 failed, 2 timeout)")
    parser.add_argument("--interval", type=int, default=120, help="with --wait, seconds between polls")
    parser.add_argument("--max-wait", type=int, default=6 * 3600, help="with --wait, give up after this many seconds")
    parser.add_argument("--lane", action="append", help="limit to a lane key (repeatable)")
    parser.add_argument("--subject", action="append", help="limit to a subject key (repeatable)")
    args = parser.parse_args(argv)

    header, ledger = load_ledger(args.ledger)
    cells = list(iter_cells(ledger, args.lane, args.subject))

    if (args.live or args.status or args.wait) and not core.KR_API_TOKEN:
        print("KR_API_TOKEN is required for --live, --status and --wait.", file=sys.stderr)
        return 1

    if args.wait:
        return wait_for_jobs(args.ledger, interval=args.interval, max_wait=args.max_wait)

    if args.status:
        counts = refresh_status(args.ledger, header, ledger, full=args.full)
        print("status:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "no jobs")
        return 0

    if not args.live:
        pending = [(s, lane) for s, lane in cells if not job_id_of(s, lane["key"])]
        print(f"DRY RUN: {len(pending)} of {len(cells)} cells would be submitted via {core.KR_BASE_URL}")
        broken = contract_rules(pending)
        for (subject, lane), rules in zip(pending, broken):
            source = (
                "data:image/png;base64,"
                if lane["engine"] in SOURCE_ENGINES
                or (lane["engine"] == "krea2" and (subject.get("source_image_id") or subject.get("source_url")))
                else None
            )
            body = (
                build_targeted_request(ledger, lane, subject, source)
                if lane["engine"] == "sdxl-targeted"
                else build_request(ledger, lane, subject, source)
            )
            if lane["engine"] in VIDEO_ENGINES:
                last = f" -> ArtImage {subject['last_image_id']}" if subject.get("last_image_id") else ""
                print(f"    frames: ArtImage {subject.get('source_image_id')}{last}, {body['durationSeconds']}s")
            elif source:
                extra = f", reference ArtImage {subject['reference_image_id']}" if subject.get("reference_image_id") else ""
                crop = f", crop {subject['source_crop']}" if subject.get("source_crop") else ""
                crop += f", masked {subject['mask_box']} via /api/comfy/kontext/enqueue" if subject.get("mask_box") else ""
                crop += ", explicit target regions via /api/art/inpaint-targets" if lane["engine"] == "sdxl-targeted" else ""
                print(f"    source: ArtImage {subject.get('source_image_id')}{crop}{extra}")
            printable = body.get("promptString") or body.get("prompt") or ""
            if "width" in body and "height" in body:
                width, height = body["width"], body["height"]
            else:
                width, height = core.parse_size(subject.get("size"))
            print(f'  {subject["key"]} [{lane["key"]}] {width}x{height} "{printable[:70]}"')
            if rules:
                print(f"    REJECTED by the prompt contract {rules}: --live will skip this cell")
        return 0

    if any(is_waiting(subject) for subject, _ in cells):
        # The sweep submits before it refreshes, so without this a finished still would only be
        # noticed at the end of one run and its next step submitted a whole run (6 hours) later.
        refresh_status(args.ledger, header, ledger)
    submitted, failures = submit(args.ledger, header, ledger, cells)
    print(f"{submitted} submitted, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
