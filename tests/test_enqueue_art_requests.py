import pytest
import yaml

import scripts.enqueue_art_requests as enq

LEDGER = {
    "project_slug": "comic-creator",
    "designer": "Comic Studio",
    "is_public": True,
    "lanes": [
        {"key": "zimage-turbo", "engine": "zimage", "prompt": "prose"},
        {
            "key": "il",
            "engine": "comfy",
            "checkpoint": "Illustrious/x.safetensors",
            "prompt": "tags",
            "prefix": "masterpiece",
            "suffix": "gritty",
        },
    ],
    "subjects": [
        {
            "key": "s1",
            "size": "1344x768",
            "prompt_prose": "a koala ronin on a dune",
            "prompt_tags": "anthro, koala",
            "negative": "nsfw, lowres",
            "jobs": {"zimage-turbo": None, "il": None},
        }
    ],
}


def _ledger(tmp_path):
    path = tmp_path / "ledger.yaml"
    path.write_text("# header line\n" + yaml.safe_dump(LEDGER, sort_keys=False))
    return path


def test_prose_lane_request_has_no_checkpoint_or_negative():
    body = enq.build_request(LEDGER, LEDGER["lanes"][0], LEDGER["subjects"][0])
    assert body["engine"] == "zimage"
    assert body["promptString"] == "a koala ronin on a dune"
    assert (body["width"], body["height"]) == (1344, 768)
    assert "checkpoint" not in body and "negativePrompt" not in body
    assert body["projectSlug"] == "comic-creator" and body["isPublic"] is True


def test_tag_lane_request_wraps_tags_and_carries_negative():
    body = enq.build_request(LEDGER, LEDGER["lanes"][1], LEDGER["subjects"][0])
    assert body["promptString"] == "masterpiece, anthro, koala, gritty"
    assert body["checkpoint"] == "Illustrious/x.safetensors"
    assert body["negativePrompt"] == "nsfw, lowres"
    assert not {"steps", "cfg", "sampler", "scheduler"} & body.keys()


def test_comfy_lane_carries_author_settings_only_when_set():
    lane = dict(LEDGER["lanes"][1], sampler="euler_ancestral", scheduler="normal", cfg=5)
    body = enq.build_request(LEDGER, lane, LEDGER["subjects"][0])
    assert (body["sampler"], body["cfg"]) == ("euler_ancestral", 5)
    assert "steps" not in body and "scheduler" not in body
    prose = dict(LEDGER["lanes"][0], sampler="euler")
    assert "sampler" not in enq.build_request(LEDGER, prose, LEDGER["subjects"][0])


def test_round4_ledger_is_a_fair_bakeoff():
    from pathlib import Path

    ledger = yaml.safe_load(
        Path("projects/comic-creator/issues/zuzu-koala-assassin-01/ART-ROUND-4.yaml").read_text()
    )
    cells = list(enq.iter_cells(ledger))
    assert len(cells) == 42
    assert ledger["is_public"] is False
    assert all(lane["checkpoint"].startswith("Illustrious/") for lane in ledger["lanes"])
    assert len({(lane["prefix"], lane["suffix"], lane["prompt"]) for lane in ledger["lanes"]}) == 1
    assert not any(k in lane for lane in ledger["lanes"] for k in ("steps", "cfg", "sampler", "scheduler"))


def test_subject_that_names_a_lane_renders_only_there():
    ledger = dict(LEDGER, subjects=[dict(LEDGER["subjects"][0], key="a", lane="il"), dict(LEDGER["subjects"][0], key="b")])
    cells = [(s["key"], lane["key"]) for s, lane in enq.iter_cells(ledger)]
    assert cells == [("a", "il"), ("b", "zimage-turbo"), ("b", "il")]


def test_submit_writes_job_ids_back_and_skips_existing(tmp_path):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    calls = []

    def post(body):
        calls.append(body)
        return 200, {"success": True, "data": {"jobId": 100 + len(calls)}}

    cells = list(enq.iter_cells(ledger))
    assert enq.submit(path, header, ledger, cells, post=post) == (2, 0)
    text = path.read_text()
    assert text.startswith("# header line\n")
    saved = yaml.safe_load(text)
    assert saved["subjects"][0]["jobs"] == {"zimage-turbo": 101, "il": 102}

    header, ledger = enq.load_ledger(path)
    assert enq.submit(path, header, ledger, list(enq.iter_cells(ledger)), post=post) == (0, 0)
    assert len(calls) == 2


def test_failed_submit_leaves_cell_empty(tmp_path):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    result = enq.submit(path, header, ledger, list(enq.iter_cells(ledger, ["il"])), post=lambda b: (402, {"message": "no mana"}))
    assert result == (0, 1)
    assert yaml.safe_load(path.read_text())["subjects"][0]["jobs"]["il"] is None


def test_contract_violating_prompt_is_never_posted(tmp_path):
    # Kind Robots only checks the contract at claim time, so a ", no text." prompt got
    # a job id, failed, and was never resubmitted (zuzu-showdown T008, 2026-10-10).
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["prompt_prose"] = "a koala ronin on a dune, no text."
    calls = []
    cells = list(enq.iter_cells(ledger, ["zimage-turbo"]))
    result = enq.submit(path, header, ledger, cells, post=lambda b: calls.append(b) or (200, {"data": {"jobId": 1}}))
    assert result == (0, 1) and calls == []
    assert not (ledger["subjects"][0].get("jobs") or {}).get("zimage-turbo")


def test_live_contract_rule_blocks_the_cell_on_its_engine(tmp_path):
    # The Python mirror knows only the negation rules: weird-humboldt ck-grove went out
    # twice with "rising out of frame" and failed [frame-noun] at claim (ArtJobs 40921,
    # 40962). The real contract runs per cell, with that cell's engine.
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    seen = []

    def live(rows):
        seen.extend(rows)
        return [{"id": r["id"], "violations": [{"rule": "frame-noun", "detail": "x"}] if r["engine"] == "zimage" else []}
                for r in rows]

    calls = []
    cells = list(enq.iter_cells(ledger))
    result = enq.submit(path, header, ledger, cells, live=live,
                        post=lambda b: calls.append(b) or (200, {"data": {"jobId": 7}}))
    assert result == (1, 1)
    assert [c["engine"] for c in calls] == ["comfy"]
    assert {r["engine"] for r in seen} == {"zimage", "comfy"}
    assert next(r for r in seen if r["engine"] == "comfy")["prompt"] == "masterpiece, anthro, koala, gritty"
    assert not ledger["subjects"][0]["jobs"]["zimage-turbo"]


def test_without_a_kind_robots_checkout_the_mirror_still_guards(tmp_path):
    cells = [({"key": "s", "prompt_prose": "a koala ronin on a dune, no text."}, {"key": "p", "engine": "zimage"}),
             ({"key": "t", "prompt_prose": "a koala ronin on a dune"}, {"key": "p", "engine": "zimage"})]
    rules = enq.contract_rules(cells, live=lambda rows: None)
    assert rules[0] and rules[1] == []


def test_live_checker_reads_only_unsubmitted_ledger_cells(tmp_path):
    from scripts import check_art_prompts_live_contract as live_check

    path = _ledger(tmp_path)
    ledger = yaml.safe_load(path.read_text())
    ledger["subjects"][0]["jobs"]["il"] = 55
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    (tmp_path / "notes.yaml").write_text("items: [1, 2]\n")
    rows = live_check.ledger_rows([path, tmp_path / "notes.yaml"])
    assert [(r["id"], r["engine"]) for r in rows] == [("ledger.yaml:s1[zimage-turbo]", "zimage")]
    assert rows[0]["prompt"] == "a koala ronin on a dune"


def test_live_contract_falls_back_to_github_without_a_checkout(tmp_path, monkeypatch):
    # CI runners have no kind_robots beside conductor; the preflight must still read the
    # real contract rather than quietly running the negation mirror alone (ArtJobs 47984-48125).
    from scripts import check_art_prompts_live_contract as live_check

    fetched = []
    monkeypatch.setattr(live_check, "fetch_raw", lambda ref, path: fetched.append((ref, path)) or path)
    sources = live_check.contract_sources(tmp_path / "missing", "origin/main")
    assert sources == (live_check.CONTRACT, live_check.QUALITY)
    assert fetched == [("origin/main", live_check.CONTRACT), ("origin/main", live_check.QUALITY)]

    def offline(ref, path):
        raise OSError("network down")

    monkeypatch.setattr(live_check, "fetch_raw", offline)
    assert live_check.contract_sources(tmp_path / "missing", "origin/main") is None


def test_refresh_status_records_art_image(tmp_path):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = {"zimage-turbo": 7, "il": None}
    counts = enq.refresh_status(path, header, ledger, get=lambda job_id: (200, {"data": {"job": {"status": "DONE", "artImageId": 9}}}))
    assert counts == {"DONE": 1}
    saved = yaml.safe_load(path.read_text())
    assert saved["subjects"][0]["art"] == {"zimage-turbo": {"status": "DONE", "art_image_id": 9}}



def test_refresh_status_keeps_a_delivered_image_when_the_lookup_fails(tmp_path):
    # A relay 502 says nothing about the job; it must not erase a recorded ArtImage id.
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = {"zimage-turbo": 7}
    ledger["subjects"][0]["art"] = {"zimage-turbo": {"status": "DONE", "art_image_id": 9}}
    counts = enq.refresh_status(path, header, ledger, get=lambda job_id: (502, "Bad Gateway"), full=True)
    assert counts == {"HTTP502": 1}
    saved = yaml.safe_load(path.read_text())
    assert saved["subjects"][0]["art"] == {"zimage-turbo": {"status": "DONE", "art_image_id": 9}}

def test_refresh_status_leaves_a_rejected_lane_alone(tmp_path):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = {"zimage-turbo": 7}
    ledger["subjects"][0]["art"] = {"zimage-turbo": {"status": "REJECTED", "art_image_id": None}}
    enq.refresh_status(path, header, ledger, get=lambda job_id: (200, {"data": {"job": {"status": "DONE", "artImageId": 9}}}))
    saved = yaml.safe_load(path.read_text())
    assert saved["subjects"][0]["art"] == {"zimage-turbo": {"status": "REJECTED", "art_image_id": None}}


def test_refresh_status_skips_job_ids_listed_as_rejected(tmp_path):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = {"zimage-turbo": 7}
    ledger["subjects"][0]["rejected"] = [7]
    enq.refresh_status(path, header, ledger, get=lambda job_id: (200, {"data": {"job": {"status": "DONE", "artImageId": 9}}}))
    assert "zimage-turbo" not in (yaml.safe_load(path.read_text())["subjects"][0].get("art") or {})


KONTEXT_LEDGER = {
    "lanes": [{"key": "angles", "engine": "kontext", "prompt": "prose", "steps": 20, "guidance": 2.5}],
    "subjects": [
        {"key": "front", "size": "832x1216", "prompt_prose": "turn him around", "source_image_id": 7, "jobs": {}},
        {"key": "back", "size": "832x1216", "prompt_prose": "show his back", "source_image_id": 7, "jobs": {}},
    ],
}


def test_kontext_lane_sends_source_image_and_settings():
    lane, subject = KONTEXT_LEDGER["lanes"][0], KONTEXT_LEDGER["subjects"][0]
    body = enq.build_request(KONTEXT_LEDGER, lane, subject, "data:image/png;base64,AAAA")
    assert body["engine"] == "kontext"
    assert body["sourceImageBase64"] == "data:image/png;base64,AAAA"
    assert body["steps"] == 20 and body["guidance"] == 2.5
    assert "negativePrompt" not in body and "checkpoint" not in body

    assert "seed" not in body


def test_seed_comes_from_the_subject_then_the_lane():
    lane = {**KONTEXT_LEDGER["lanes"][0], "seed": 11}
    subject = KONTEXT_LEDGER["subjects"][0]
    body = enq.build_request(KONTEXT_LEDGER, lane, subject, "data:image/png;base64,AAAA")
    assert body["seed"] == 11
    body = enq.build_request(KONTEXT_LEDGER, lane, {**subject, "seed": 0}, "data:image/png;base64,AAAA")
    assert body["seed"] == 0


def test_kontext_lane_without_source_image_is_refused():
    lane, subject = KONTEXT_LEDGER["lanes"][0], KONTEXT_LEDGER["subjects"][0]
    try:
        enq.build_request(KONTEXT_LEDGER, lane, subject)
    except ValueError as exc:
        assert "source_image_id" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("expected ValueError")


IMG2IMG_LEDGER = {
    "cast_loras": False,
    "lanes": [
        {
            "key": "house-i2i",
            "engine": "sdxl-img2img",
            "prompt": "tags",
            "checkpoint": "Illustrious/arthemyWesternArt_v30.safetensors",
            "steps": 30,
            "cfg": 5,
            "sampler": "euler_ancestral",
            "denoise": 0.6,
        }
    ],
    "subjects": [
        {
            "key": "mole-success",
            "size": "1344x768",
            "prompt_tags": "solo, anthro mole, relieved smile",
            "negative": "fox, wolf",
            "source_image_id": 245600,
            "seed": 3,
            "jobs": {},
        }
    ],
}


def test_sdxl_img2img_lane_sends_source_denoise_and_house_settings():
    lane, subject = IMG2IMG_LEDGER["lanes"][0], IMG2IMG_LEDGER["subjects"][0]
    body = enq.build_request(IMG2IMG_LEDGER, lane, subject, "data:image/png;base64,AAAA")
    assert body["engine"] == "sdxl-img2img"
    assert body["sourceImageBase64"] == "data:image/png;base64,AAAA"
    assert body["checkpoint"] == "Illustrious/arthemyWesternArt_v30.safetensors"
    assert (body["steps"], body["cfg"], body["sampler"]) == (30, 5, "euler_ancestral")
    assert body["denoise"] == 0.6 and body["negativePrompt"] == "fox, wolf" and body["seed"] == 3
    body = enq.build_request(IMG2IMG_LEDGER, lane, {**subject, "denoise": 0.75}, "data:image/png;base64,AAAA")
    assert body["denoise"] == 0.75


def test_sdxl_img2img_lane_without_source_image_is_refused():
    lane, subject = IMG2IMG_LEDGER["lanes"][0], IMG2IMG_LEDGER["subjects"][0]
    try:
        enq.build_request(IMG2IMG_LEDGER, lane, subject)
    except ValueError as exc:
        assert "source_image_id" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("expected ValueError")


def test_submit_fetches_the_img2img_source(tmp_path):
    path = tmp_path / "img2img.yaml"
    path.write_text(yaml.safe_dump(IMG2IMG_LEDGER, sort_keys=False))
    header, ledger = enq.load_ledger(path)
    fetched, sent = [], []
    enq.submit(
        path,
        header,
        ledger,
        list(enq.iter_cells(ledger)),
        post=lambda body: (sent.append(body), (200, {"data": {"jobId": 5}}))[1],
        fetch_source=lambda image_id: (fetched.append(image_id), "data:image/png;base64,BBBB")[1],
    )
    assert fetched == [245600]
    assert sent[0]["sourceImageBase64"] == "data:image/png;base64,BBBB"


def test_submit_fetches_each_source_image_once(tmp_path):
    path = tmp_path / "kontext.yaml"
    path.write_text(yaml.safe_dump(KONTEXT_LEDGER, sort_keys=False))
    header, ledger = enq.load_ledger(path)
    fetched, sent = [], []

    def fetch(image_id):
        fetched.append(image_id)
        return "data:image/webp;base64,BBBB"

    def post(body):
        sent.append(body)
        return 200, {"data": {"jobId": 100 + len(sent)}}

    cells = list(enq.iter_cells(ledger))
    assert enq.submit(path, header, ledger, cells, post=post, fetch_source=fetch) == (2, 0)
    assert fetched == [7]
    assert all(b["sourceImageBase64"] == "data:image/webp;base64,BBBB" for b in sent)
    assert yaml.safe_load(path.read_text())["subjects"][1]["jobs"]["angles"] == 102


def test_plain_source_passes_through_without_pil():
    subject = {"source_image_id": 7}
    assert enq.compose_source(subject, lambda image_id: f"data:image/png;base64,{image_id}") == "data:image/png;base64,7"


def _png(color, size):
    import base64
    import io

    from PIL import Image

    buffer = io.BytesIO()
    Image.new("RGB", size, color).save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def test_source_pad_centres_a_portrait_in_a_widescreen_canvas():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    images = {1: _png("red", (832, 1216))}
    out = enq._decode_data_url(enq.compose_source({"source_image_id": 1, "source_pad": "16:9"}, images.get))
    assert out.size == (2162, 1216)
    left = (2162 - 832) // 2
    assert out.getpixel((left + 10, 600)) == (255, 0, 0)
    assert out.getpixel((10, 600)) == (255, 255, 255)
    assert out.getpixel((2150, 600)) == (255, 255, 255)


def test_source_pad_leaves_a_matching_image_alone_and_refuses_nonsense():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    images = {1: _png("blue", (1600, 900))}
    out = enq._decode_data_url(enq.compose_source({"source_image_id": 1, "source_pad": "16:9"}, images.get))
    assert out.size == (1600, 900)
    with pytest.raises(ValueError):
        enq.compose_source({"source_image_id": 1, "source_pad": "wide"}, images.get)


def test_source_crop_and_reference_stitch_geometry():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    images = {1: _png("red", (300, 200)), 2: _png("blue", (100, 400))}
    fetched = []

    def fetch(image_id):
        fetched.append(image_id)
        return images[image_id]

    subject = {"source_image_id": 1, "source_crop": [0, 0, 1 / 3, 1], "reference_image_id": 2}
    out = enq._decode_data_url(enq.compose_source(subject, fetch))
    # Source cropped to its left third (100x200); reference 100x400 scaled to height 200 (50 wide), on the left.
    assert out.size == (150, 200)
    assert out.getpixel((10, 100)) == (0, 0, 255)
    assert out.getpixel((140, 100)) == (255, 0, 0)
    assert sorted(fetched) == [1, 2]


def test_bad_crop_is_refused():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    subject = {"source_image_id": 1, "source_crop": [0.6, 0, 0.4, 1]}
    with pytest.raises(ValueError):
        enq.compose_source(subject, lambda image_id: _png("red", (10, 10)))


def test_source_flip_mirrors_the_source_only():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    import base64
    import io

    from PIL import Image

    image = Image.new("RGB", (20, 10), "red")
    image.paste(Image.new("RGB", (10, 10), "blue"), (0, 0))  # blue on the left half
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    source = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    out = enq._decode_data_url(enq.compose_source({"source_image_id": 1, "source_flip": True}, lambda _: source))
    assert out.getpixel((2, 5)) == (255, 0, 0) and out.getpixel((17, 5)) == (0, 0, 255)


def test_masked_subject_goes_to_the_kontext_route_with_a_mask(tmp_path):
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    ledger = {
        "designer": "Comic Studio",
        "lanes": [{"key": "angles", "engine": "kontext", "prompt": "prose", "steps": 20, "guidance": 2.5}],
        "subjects": [
            {"key": "stump", "size": "40x20", "prompt_prose": "a stump", "source_image_id": 7,
             "mask_box": [0, 0, 0.5, 1], "jobs": {}},
            {"key": "plain", "size": "40x20", "prompt_prose": "turn", "source_image_id": 7, "jobs": {}},
        ],
    }
    path = tmp_path / "masked.yaml"
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    header, loaded = enq.load_ledger(path)
    sent = []

    def post(body):
        sent.append(body)
        return 200, {"data": {"jobId": len(sent)}}

    cells = list(enq.iter_cells(loaded))
    assert enq.submit(path, header, loaded, cells, post=post, fetch_source=lambda _: _png("red", (40, 20))) == (2, 0)
    masked, plain = sent
    assert set(masked) >= {"prompt", "imageData", "maskData", "width", "height", "steps", "guidance", "designer"}
    assert "promptString" not in masked and enq.request_url(masked).endswith("/api/comfy/kontext/enqueue")
    assert enq.request_url(plain).endswith("/api/art/enqueue") and "maskData" not in plain
    mask = enq._decode_data_url(masked["maskData"])
    assert mask.size == (40, 20)
    assert mask.getpixel((5, 10)) == (255, 255, 255) and mask.getpixel((35, 10)) == (0, 0, 0)


def test_masked_request_carries_the_ledger_priority():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    lane = {"key": "tank", "engine": "kontext", "prompt": "prose"}
    subject = {"key": "tank", "size": "40x20", "prompt_prose": "a tank"}
    source = _png("red", (40, 20))
    mask = enq.make_mask(source, [0, 0, 0.5, 1])
    assert enq.build_masked_request({"priority": 1000}, lane, subject, source, mask)["priority"] == 1000
    assert enq.build_masked_request({"priority": 1000}, lane, {**subject, "priority": 300}, source, mask)["priority"] == 300
    assert "priority" not in enq.build_masked_request({}, lane, subject, source, mask)
    with pytest.raises(ValueError):
        enq.build_masked_request({"priority": 5000}, lane, subject, source, mask)


def test_masked_request_carries_denoise():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    lane = {"key": "mouth", "engine": "kontext", "prompt": "prose", "denoise": 0.8}
    subject = {"key": "mouth", "size": "40x20", "prompt_prose": "a mouth"}
    source = _png("red", (40, 20))
    mask = enq.make_mask(source, [0, 0, 0.5, 1])
    assert enq.build_masked_request({}, lane, subject, source, mask)["denoise"] == 0.8
    assert enq.build_masked_request({}, lane, {**subject, "denoise": 0.7}, source, mask)["denoise"] == 0.7
    assert "denoise" not in enq.build_masked_request({}, {**lane, "denoise": None}, subject, source, mask)
    with pytest.raises(ValueError):
        enq.build_masked_request({}, lane, {**subject, "denoise": 0.1}, source, mask)


def test_bad_mask_box_is_refused():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    with pytest.raises(ValueError):
        enq.make_mask(_png("red", (10, 10)), [0.8, 0, 0.2, 1])


def test_mask_box_accepts_several_boxes():
    pytest = __import__("pytest")
    pytest.importorskip("PIL")
    mask = enq._decode_data_url(enq.make_mask(_png("red", (40, 20)), [[0, 0, 0.25, 1], [0.75, 0, 1, 1]]))
    assert mask.getpixel((2, 10)) == (255, 255, 255)
    assert mask.getpixel((20, 10)) == (0, 0, 0)
    assert mask.getpixel((38, 10)) == (255, 255, 255)


def test_source_image_fetch_sends_the_token(monkeypatch):
    # Private files need an authorized viewer (kind_robots#3235); an anonymous fetch 404s.
    monkeypatch.setattr(enq.core, "KR_API_TOKEN", "tok")
    monkeypatch.setattr(
        enq.core, "http_json", lambda *a, **k: (200, {"data": {"imagePath": "/images/generated/a.webp"}})
    )
    seen = {}

    class Response:
        headers = type("H", (), {"get_content_type": staticmethod(lambda: "image/webp")})()

        def read(self):
            return b"img"

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    def fake_urlopen(request, timeout=None):
        seen["url"] = request.full_url
        seen["auth"] = request.get_header("Authorization")
        return Response()

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    assert enq.fetch_source_image(1) == "data:image/webp;base64,aW1n"
    assert seen["url"].endswith("/images/generated/a.webp")
    assert seen["auth"] == "Bearer tok"


def test_loras_ride_on_comfy_requests_subject_first():
    ledger = {"is_public": False}
    lane = {"key": "a", "engine": "comfy", "prompt": "tags", "loras": [{"resource_id": 7}]}
    subject = {"key": "s", "size": "832x1216", "prompt_tags": "zuzukoala, front view"}
    assert enq.build_request(ledger, lane, subject)["loras"] == [{"resourceId": 7, "strength": 0.8}]
    subject["loras"] = [{"resource_id": "4593", "strength": 0.6}]
    assert enq.build_request(ledger, lane, subject)["loras"] == [{"resourceId": 4593, "strength": 0.6}]
    assert "loras" not in enq.build_request(ledger, {**lane, "loras": None}, {**subject, "loras": []})


def test_series_cast_loras_ride_only_on_subjects_that_name_the_character():
    ledger = {"series": "zuzu-koala-assassin"}
    lane = {"key": "a", "engine": "comfy", "prompt": "tags", "checkpoint": "Illustrious/arthemyWesternArt_v30.safetensors"}
    zuzu = {"key": "z", "size": "832x1216", "prompt_tags": "anthro koala, straw hat"}
    assert enq.build_request(ledger, lane, zuzu)["loras"] == [{"resourceId": 4593, "strength": 0.8}]
    siblings = {**zuzu, "prompt_tags": "the older sister carries the toddler"}
    assert enq.build_request(ledger, lane, siblings)["loras"] == [
        {"resourceId": 4583, "strength": 0.6},
        {"resourceId": 4588, "strength": 0.6},
    ]
    # Zuzu and the abbess fuse with any second LoRA (stacks: false), so a shared frame gets none.
    assert "loras" not in enq.build_request(ledger, lane, {**zuzu, "prompt_tags": "the koala bandages the coyote"})
    assert "loras" not in enq.build_request(ledger, lane, {**zuzu, "prompt_tags": "the abbess grips the sister"})
    assert enq.build_request(ledger, lane, {**zuzu, "prompt_tags": "the abbess at the gate"})["loras"] == [
        {"resourceId": 4595, "strength": 0.8}
    ]
    assert "loras" not in enq.build_request(ledger, lane, {**zuzu, "prompt_tags": "empty desert, coyotes"})
    assert "loras" not in enq.build_request(ledger, lane, {**zuzu, "prompt_tags": "a crowd of otter nuns"})


def test_series_cast_loras_respect_opt_outs_and_lane_family():
    ledger = {"series": "zuzu-koala-assassin"}
    lane = {"key": "a", "engine": "comfy", "prompt": "tags", "checkpoint": "Illustrious/arthemyWesternArt_v30.safetensors"}
    zuzu = {"key": "z", "size": "832x1216", "prompt_tags": "anthro koala"}
    assert "loras" not in enq.build_request({**ledger, "cast_loras": False}, lane, zuzu)
    assert "loras" not in enq.build_request(ledger, {**lane, "checkpoint": "SDXL/other.safetensors"}, zuzu)
    assert "loras" not in enq.build_request({"series": "another-series"}, lane, zuzu)
    assert "loras" not in enq.build_request(ledger, lane, {**zuzu, "loras": []}), "an explicit empty list wins"
    assert enq.build_request(ledger, lane, {**zuzu, "loras": [{"resource_id": 9}]})["loras"] == [
        {"resourceId": 9, "strength": 0.8}
    ]


VIDEO_LEDGER = {
    "project_slug": "zuzu-pinball",
    "lanes": [
        {"key": "wan-clips", "engine": "wan", "prompt": "prose", "fps": 16},
        {"key": "ltx-clips", "engine": "ltx", "prompt": "prose", "output_format": "webm"},
    ],
    "subjects": [
        {
            "key": "snap",
            "size": "640x640",
            "source_image_id": 7,
            "last_image_id": 8,
            "duration": 1.5,
            "prompt_prose": "the crocodile snaps his jaws shut",
            "negative": "blurry,\n  morphing",
            "lane": "wan-clips",
        },
        {
            "key": "idle",
            "size": "640x640",
            "source_image_id": 7,
            "duration": 2,
            "loop": True,
            "prompt_prose": "the crocodile breathes",
            "lane": "ltx-clips",
        },
    ],
}


def test_video_lane_animates_between_first_and_last_frames():
    lane, subject = VIDEO_LEDGER["lanes"][0], VIDEO_LEDGER["subjects"][0]
    body = enq.build_request(VIDEO_LEDGER, lane, subject, "data:image/png;base64,FIRST", "data:image/png;base64,LAST")
    assert body["engine"] == "wan"
    assert body["firstImageBase64"] == "data:image/png;base64,FIRST"
    assert body["secondImageBase64"] == "data:image/png;base64,LAST"
    assert body["fps"] == 16 and body["durationSeconds"] == 1.5
    assert body["loop"] is False and body["outputFormat"] == "webp"
    assert body["negativePrompt"] == "blurry, morphing"
    assert "renderScale" not in body and "sourceImageBase64" not in body


def test_ltx_lane_states_its_render_scale_and_an_empty_negative():
    lane, subject = VIDEO_LEDGER["lanes"][1], VIDEO_LEDGER["subjects"][1]
    body = enq.build_request(VIDEO_LEDGER, lane, subject, "data:image/png;base64,FIRST")
    assert body["renderScale"] == 1.0 and body["outputFormat"] == "webm"
    assert body["loop"] is True and body["negativePrompt"] == ""
    assert "secondImageBase64" not in body


def test_video_cell_needs_a_first_frame_and_a_duration():
    lane, subject = VIDEO_LEDGER["lanes"][0], VIDEO_LEDGER["subjects"][0]
    for args in ((subject, None), ({**subject, "duration": None}, "data:image/png;base64,A")):
        try:
            enq.build_request(VIDEO_LEDGER, lane, *args)
        except ValueError:
            pass
        else:  # pragma: no cover
            raise AssertionError("expected ValueError")


def test_submit_fetches_both_frames_of_a_video_cell(tmp_path):
    path = tmp_path / "clips.yaml"
    path.write_text(yaml.safe_dump(VIDEO_LEDGER, sort_keys=False))
    header, ledger = enq.load_ledger(path)
    sent = []

    def post(body):
        sent.append(body)
        return 200, {"data": {"jobId": 500 + len(sent)}}

    cells = list(enq.iter_cells(ledger))
    assert enq.submit(path, header, ledger, cells, post=post, fetch_source=lambda i: f"data:image/png;base64,{i}") == (
        2,
        0,
    )
    assert sent[0]["firstImageBase64"].endswith(",7") and sent[0]["secondImageBase64"].endswith(",8")
    assert sent[1]["firstImageBase64"].endswith(",7") and "secondImageBase64" not in sent[1]


def test_entity_art_subject_attaches_the_render_to_its_record():
    lane = {"key": "krea2", "engine": "krea2", "prompt": "prose"}
    subject = {"key": "tiger", "size": "1024x1024", "prompt_prose": "Tiger. A tiger on a rock.",
               "entity_art": {"type": "facet", "id": 4321}}
    body = enq.build_request({"project_slug": "hybridizer"}, lane, subject)
    assert body["entityArt"] == {"entityType": "facet", "entityId": 4321, "field": "imagePath",
                                 "preserveOriginal": True, "mode": "recreate"}


def test_entity_art_refuses_a_missing_id_or_a_source_lane():
    import pytest

    lane = {"key": "krea2", "engine": "krea2", "prompt": "prose"}
    with pytest.raises(ValueError):
        enq.build_request({}, lane, {"key": "x", "prompt_prose": "a", "entity_art": {"type": "facet", "id": None}})
    kontext = {"key": "k", "engine": "kontext", "prompt": "prose"}
    with pytest.raises(ValueError):
        enq.build_request({}, kontext, {"key": "x", "prompt_prose": "a", "entity_art": {"type": "facet", "id": 7}},
                          source_image="data:image/png;base64,")


def test_subject_without_entity_art_sends_none():
    body = enq.build_request(LEDGER, LEDGER["lanes"][0], LEDGER["subjects"][0])
    assert "entityArt" not in body


def test_submit_fetches_a_source_url_when_there_is_no_art_image(tmp_path):
    """A shipped game file with no ArtImage of its own can be the Kontext source (doodle restyles)."""
    ledger = {
        "lanes": KONTEXT_LEDGER["lanes"],
        "subjects": [{"key": "boss", "size": "1344x768", "prompt_prose": "restyle this boss",
                      "source_url": "/rainbow-princess-art/bosses/b01-phase1.webp", "jobs": {}}],
    }
    path = tmp_path / "doodle.yaml"
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    header, loaded = enq.load_ledger(path)
    fetched, sent = [], []
    enq.submit(
        path,
        header,
        loaded,
        list(enq.iter_cells(loaded)),
        post=lambda body: (sent.append(body), (200, {"data": {"jobId": 9}}))[1],
        fetch_source=lambda source: (fetched.append(source), "data:image/webp;base64,CCCC")[1],
    )
    assert fetched == ["/rainbow-princess-art/bosses/b01-phase1.webp"]
    assert sent[0]["sourceImageBase64"] == "data:image/webp;base64,CCCC"


def test_source_matte_flattens_a_transparent_sprite_and_upscales_it():
    import base64
    import io

    import pytest

    Image = pytest.importorskip("PIL.Image")

    sprite = Image.new("RGBA", (40, 20), (0, 0, 0, 0))
    sprite.paste((255, 0, 0, 255), (10, 5, 30, 15))
    buffer = io.BytesIO()
    sprite.save(buffer, "PNG")
    data_url = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    subject = {"source_url": "/sprite.webp", "source_matte": "#00ff00", "source_min_edge": 200}
    out = enq.compose_source(subject, lambda _source: data_url)
    image = Image.open(io.BytesIO(base64.b64decode(out.split(",", 1)[1]))).convert("RGB")
    assert image.size == (400, 200)
    assert image.getpixel((5, 5)) == (0, 255, 0)
    assert image.getpixel((200, 100))[0] > 200


def test_source_margin_frames_a_sprite_in_the_matte_colour():
    import base64
    import io

    import pytest

    Image = pytest.importorskip("PIL.Image")

    sprite = Image.new("RGBA", (40, 20), (255, 0, 0, 255))
    buffer = io.BytesIO()
    sprite.save(buffer, "PNG")
    data_url = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    subject = {
        "source_url": "/sprite.webp",
        "source_matte": "#00ff00",
        "source_min_edge": 200,
        "source_margin": 0.25,
    }
    out = enq.compose_source(subject, lambda _source: data_url)
    image = Image.open(io.BytesIO(base64.b64decode(out.split(",", 1)[1]))).convert("RGB")
    # Upscaled to 400x200 first, then a 100 px green border (a quarter of the longer edge) on every side.
    assert image.size == (600, 400)
    assert image.getpixel((50, 200)) == (0, 255, 0)
    assert image.getpixel((300, 50)) == (0, 255, 0)
    assert image.getpixel((300, 200))[0] > 200


def test_refresh_status_skips_settled_cells_unless_full(tmp_path):
    # 2026-11-11 PT: re-fetching every settled job kept freshly submitted ids off main for an hour.
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = {"zimage-turbo": 7, "il": 8}
    ledger["subjects"][0]["art"] = {"zimage-turbo": {"status": "DONE", "art_image_id": 9}}
    asked = []

    def get(job_id):
        asked.append(job_id)
        return 200, {"data": {"job": {"status": "RUNNING", "artImageId": None}}}

    counts = enq.refresh_status(path, header, ledger, get=get)
    assert asked == [8]
    assert counts == {"DONE": 1, "RUNNING": 1}
    enq.refresh_status(path, header, ledger, get=get, full=True)
    assert asked == [8, 7, 8]


def test_submit_sends_a_stable_request_key(tmp_path):
    # The key lets Kind Robots return the existing job when a lost write-back makes us resubmit.
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    cells = list(enq.iter_cells(ledger))[:1]
    sent = []

    def post(body):
        sent.append(body)
        return 201, {"data": {"jobId": 41}}

    enq.submit(path, header, ledger, cells, post=post, live=lambda rows: None)
    assert len(sent) == 1
    key = sent[0]["requestKey"]
    subject, lane = cells[0]
    assert key.startswith("conductor:ledger:")
    assert f"#{subject['key']}@{lane['key']}=" in key


def test_compose_prompt_trims_trailing_period_before_joining_suffix():
    """Regression: '...fur., hand-painted' failed COMFY claim-time provenance (2026-11-12)."""
    lane = {"prompt": "prose", "suffix": "hand-painted weird-west storybook painting"}
    subject = {"prompt_prose": "A crow traveler with feathers or fur."}
    out = enq.compose_prompt(lane, subject)
    assert out == "A crow traveler with feathers or fur, hand-painted weird-west storybook painting"
    assert ".," not in out


def test_compose_prompt_keeps_final_period_and_prefix_seam():
    lane = {"prompt": "prose", "prefix": "masterpiece, best quality.", "suffix": ""}
    subject = {"prompt_prose": "A quiet canyon at dawn."}
    assert enq.compose_prompt(lane, subject) == "masterpiece, best quality, A quiet canyon at dawn."


KREA_EDIT_LEDGER = {
    "project_slug": "shifting-desks",
    "is_public": False,
    "cast_loras": False,
    "lanes": [
        {
            "key": "krea-edit",
            "engine": "krea2",
            "prompt": "prose",
            "steps": 8,
            "cfg": 1,
            "sampler": "euler",
        }
    ],
    "subjects": [{
        "key": "rear-eyes",
        "source_image_id": 271721,
        "size": "832x1216",
        "prompt_prose": "A woman with visible eyes on the back of her head",
        "negative": "logo, text",
        "denoise": 0.63,
        "seed": 932001,
    }],
}


def test_krea2_source_image_is_not_silently_dropped():
    lane, subject = KREA_EDIT_LEDGER["lanes"][0], KREA_EDIT_LEDGER["subjects"][0]
    data = "data:image/webp;base64,YWJj"
    body = enq.build_request(KREA_EDIT_LEDGER, lane, subject, data)
    assert body["engine"] == "krea2"
    assert body["sourceImageBase64"] == data
    assert body["denoise"] == 0.63
    assert (body["steps"], body["cfg"], body["sampler"]) == (8, 1, "euler")
    assert body["negativePrompt"] == "logo, text"
    assert body["isPublic"] is False

    try:
        enq.build_request(KREA_EDIT_LEDGER, lane, subject)
    except ValueError as exc:
        assert "source_image_id" in str(exc)
    else:
        raise AssertionError("Krea edit must fail closed without source bytes")


def test_krea2_source_is_fetched_once_and_prompt_only_is_still_supported(tmp_path):
    path = tmp_path / "krea.yaml"
    path.write_text(yaml.safe_dump(KREA_EDIT_LEDGER, sort_keys=False))
    header, ledger = enq.load_ledger(path)
    seen = []
    fetched = []
    result = enq.submit(
        path,
        header,
        ledger,
        list(enq.iter_cells(ledger)),
        post=lambda body: (seen.append(body), (200, {"data": {"jobId": 80001}}))[1],
        fetch_source=lambda image_id: (
            fetched.append(image_id), "data:image/webp;base64,YWJj"
        )[1],
    )
    assert result == (1, 0)
    assert fetched == [271721]
    assert seen[0]["sourceImageBase64"].startswith("data:image/webp;")

    prompt_only = dict(KREA_EDIT_LEDGER["subjects"][0])
    prompt_only.pop("source_image_id")
    body = enq.build_request(KREA_EDIT_LEDGER, ledger["lanes"][0], prompt_only)
    assert "sourceImageBase64" not in body
    assert "denoise" not in body


def test_sdxl_targeted_api_payload_has_strict_regions_and_deployment_guard():
    ledger = {
        "project_slug": "shifting-desks", "is_public": False,
        "designer": "Shifting Desks QA", "priority": 85,
    }
    lane = {
        "engine": "sdxl-targeted", "key": "sdxl-local", "prompt": "prose",
        "checkpoint": "SDXL/dreamshaperXL_v21TurboDPMSDE.safetensors",
        "steps": 8, "cfg": 2, "mode": "crop",
    }
    subject = {
        "key": "three-arm-tank", "source_image_id": 273631,
        "size": "832x1216",
        "prompt_prose": "An office worker has three fully jointed arms with a third holding an orange pen.",
        "targets": [{"type": "box", "box": [0.32, 0.47, 0.84, 0.82], "bleedPx": 16, "featherPx": 10}],
        "denoise": 0.72, "seed": 932821,
    }
    source = "data:image/png;base64,YWJj"
    body = enq.build_targeted_request(ledger, lane, subject, source)
    assert body["engine"] == "sdxl"
    assert body["imageData"] == source
    assert body["targets"] == subject["targets"]
    assert body["denoise"] == 0.72
    assert body["steps"] == 8 and body["cfg"] == 2
    assert body["isPublic"] is False
    assert body["projectSlug"] == "shifting-desks"
    assert enq.request_url(body).endswith("/api/art/inpaint-targets")
    assert enq.request_url({"maskData": source}).endswith("/api/comfy/kontext/enqueue")
    assert enq.request_url({"engine": "krea2"}).endswith("/api/art/enqueue")
    try:
        enq.build_targeted_request(ledger, lane, subject, None)
    except ValueError as exc:
        assert "real ArtImage" in str(exc)
    else:
        raise AssertionError("target edits must never silently lose source bytes")
    try:
        enq.build_targeted_request({**ledger, "is_public": True}, lane, subject, source)
    except ValueError as exc:
        assert "private" in str(exc)
    else:
        raise AssertionError("a private correction cannot be published")

def test_dry_run_uses_body_size_except_for_targeted_edits(tmp_path, monkeypatch, capsys):
    ledger = {
        "project_slug": "shifting-desks",
        "is_public": False,
        "lanes": [
            {"key": "standard", "engine": "zimage", "prompt": "prose"},
            {
                "key": "targeted",
                "engine": "sdxl-targeted",
                "prompt": "prose",
                "checkpoint": "SDXL/dreamshaperXL_v21TurboDPMSDE.safetensors",
            },
        ],
        "subjects": [
            {
                "key": "full-frame",
                "lane": "standard",
                "size": "1024x1024",
                "prompt_prose": "An office worker in a brightly lit cubicle.",
            },
            {
                "key": "third-arm",
                "lane": "targeted",
                "size": "832x1216",
                "source_image_id": 273631,
                "prompt_prose": "A third arm holds an orange pen.",
                "targets": [
                    {"type": "box", "box": [0.32, 0.47, 0.84, 0.82]},
                ],
            },
        ],
    }
    path = tmp_path / "dry-run.yaml"
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    monkeypatch.setattr(enq, "contract_rules", lambda cells: [[] for _ in cells])

    original_build = enq.build_request

    def sized_request(ledger, lane, subject, source_image=None):
        body = original_build(ledger, lane, subject, source_image)
        body["width"], body["height"] = 1536, 768
        return body

    monkeypatch.setattr(enq, "build_request", sized_request)

    assert enq.main([str(path)]) == 0
    output = capsys.readouterr().out
    assert 'full-frame [standard] 1536x768 "' in output
    assert 'third-arm [targeted] 832x1216 "' in output
    assert "explicit target regions via /api/art/inpaint-targets" in output


def test_a_framed_loop_closes_on_its_framed_first_frame(tmp_path):
    """Rainbow t-030: an idle loop names one still as both ends. With a margin or matte the first frame is
    reframed, so the last must be the same reframed image, not the raw still, or the loop cannot close."""
    import base64
    import io

    from PIL import Image

    buffer = io.BytesIO()
    Image.new("RGBA", (40, 20), (255, 0, 0, 255)).save(buffer, "PNG")
    raw = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    ledger = {
        "project_slug": "rainbow-bullet-hell-space-princess",
        "lanes": [{"key": "wan-mp4", "engine": "wan", "prompt": "prose", "fps": 16}],
        "subjects": [
            {
                "key": "idle",
                "size": "640x640",
                "source_image_id": 7,
                "last_image_id": 7,
                "source_matte": "#00ff00",
                "source_margin": 0.25,
                "duration": 2,
                "loop": True,
                "prompt_prose": "a little craft bobs in place",
                "lane": "wan-mp4",
            },
            {
                "key": "pair",
                "size": "640x640",
                "source_image_id": 7,
                "last_image_id": 8,
                "source_margin": 0.25,
                "duration": 2,
                "prompt_prose": "a little craft turns to face the other way",
                "lane": "wan-mp4",
            },
        ],
    }
    path = tmp_path / "loops.yaml"
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    header, loaded = enq.load_ledger(path)
    sent = []

    def post(body):
        sent.append(body)
        return 200, {"data": {"jobId": 700 + len(sent)}}

    enq.submit(path, header, loaded, list(enq.iter_cells(loaded)), post=post, fetch_source=lambda i: raw)
    first, second = sent[0]["firstImageBase64"], sent[0]["secondImageBase64"]
    assert first == second, "a loop's two ends are the same framed image"
    assert first != raw, "the margin and matte were applied"
    framed = Image.open(io.BytesIO(base64.b64decode(first.split(",", 1)[1])))
    assert framed.size == (60, 40) and framed.getpixel((0, 0))[:3] == (0, 255, 0)
    assert sent[1]["secondImageBase64"] == raw, "a different last image is still fetched as it is"


def test_a_framed_loop_from_a_site_file_closes_on_its_framed_first_frame(tmp_path):
    """Rainbow P-01: a sprite with no ArtImage of its own loops from its shipped file (source_url). Naming the
    same path as the last frame must reuse the framed first frame, exactly as an ArtImage id does."""
    import base64
    import io

    from PIL import Image

    buffer = io.BytesIO()
    Image.new("RGBA", (40, 20), (255, 0, 0, 255)).save(buffer, "PNG")
    raw = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
    url = "/rainbow-princess-art/doodle/enemies/guardian-kelp-warden.webp"
    ledger = {
        "project_slug": "rainbow-bullet-hell-space-princess",
        "lanes": [{"key": "wan-mp4", "engine": "wan", "prompt": "prose", "fps": 16}],
        "subjects": [
            {
                "key": "idle",
                "size": "640x640",
                "source_url": url,
                "last_image_id": url,
                "source_matte": "#00ff00",
                "source_margin": 0.25,
                "duration": 2,
                "loop": True,
                "prompt_prose": "a frilled fish waves its fins in place",
                "lane": "wan-mp4",
            }
        ],
    }
    path = tmp_path / "url-loop.yaml"
    path.write_text(yaml.safe_dump(ledger, sort_keys=False))
    header, loaded = enq.load_ledger(path)
    sent = []

    def post(body):
        sent.append(body)
        return 200, {"data": {"jobId": 800 + len(sent)}}

    enq.submit(path, header, loaded, list(enq.iter_cells(loaded)), post=post, fetch_source=lambda i: raw)
    assert sent[0]["firstImageBase64"] == sent[0]["secondImageBase64"] != raw


def test_kontext_cells_are_judged_as_flux_like_claim_does():
    """Claim infers "flux" from a Kontext graph's FluxGuidance node, so the preflight must
    send "flux" too: as "kontext" the frame-noun rule never ran and ArtJobs 77110-77113
    failed at claim on "keep the whole creature inside the frame"."""
    cells = [({"key": "b", "prompt_prose": "keep the whole creature inside the frame."},
              {"key": "kontext", "engine": "kontext"}),
             ({"key": "k", "prompt_prose": "a dune"}, {"key": "krea2", "engine": "krea2"})]
    seen = []
    enq.contract_rules(cells, live=lambda rows: seen.extend(rows) or [])
    assert [r["engine"] for r in seen] == ["flux", "krea2"]


def _wait_ledger(tmp_path, jobs):
    path = _ledger(tmp_path)
    header, ledger = enq.load_ledger(path)
    ledger["subjects"][0]["jobs"] = jobs
    enq.save_ledger(path, header, ledger)
    return path


def _clock(step=120):
    now = [0]

    def clock():
        return now[0]

    def sleep(seconds):
        now[0] += seconds

    return clock, sleep


def test_wait_returns_zero_once_the_job_finishes(tmp_path):
    path = _wait_ledger(tmp_path, {"zimage-turbo": 7, "il": None})
    replies = iter(["PENDING", "RUNNING", "RUNNING", "DONE"])
    clock, sleep = _clock()
    lines = []
    code = enq.wait_for_jobs(
        path,
        get=lambda job_id: (200, {"data": {"job": {"status": next(replies), "artImageId": 9}}}),
        sleep=sleep,
        clock=clock,
        out=lines.append,
    )
    assert code == 0
    # Only changes are printed, so a background watcher stays quiet.
    assert lines == ["status: PENDING=1", "status: RUNNING=1", "status: DONE=1"]
    assert yaml.safe_load(path.read_text())["subjects"][0]["art"]["zimage-turbo"]["art_image_id"] == 9


def test_wait_reports_a_failed_job(tmp_path):
    path = _wait_ledger(tmp_path, {"zimage-turbo": 7, "il": 8})
    statuses = {7: "DONE", 8: "FAILED"}
    clock, sleep = _clock()
    code = enq.wait_for_jobs(
        path,
        get=lambda job_id: (200, {"data": {"job": {"status": statuses[job_id], "artImageId": None}}}),
        sleep=sleep,
        clock=clock,
        out=lambda line: None,
    )
    assert code == 1


def test_wait_keeps_polling_through_a_relay_error_then_times_out(tmp_path):
    path = _wait_ledger(tmp_path, {"zimage-turbo": 7, "il": None})
    clock, sleep = _clock()
    lines = []
    code = enq.wait_for_jobs(
        path,
        interval=60,
        max_wait=300,
        get=lambda job_id: (502, "Bad Gateway"),
        sleep=sleep,
        clock=clock,
        out=lines.append,
    )
    assert code == 2
    assert lines[-1].startswith("timed out after 300s")


def test_fetch_source_image_falls_back_to_file_route_for_inline_bytes(monkeypatch):
    """A DONE render whose offload stalled has no imagePath; its bytes still serve."""
    monkeypatch.setattr(enq.core, "KR_API_TOKEN", "tok")
    monkeypatch.setattr(
        enq.core, "http_json", lambda *a, **k: (200, {"data": {"id": 287679, "imagePath": None}})
    )
    seen = {}

    class Response:
        headers = type("H", (), {"get_content_type": staticmethod(lambda: "image/png")})()

        def read(self):
            return b"img"

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    def fake_urlopen(request, timeout=None):
        seen["url"] = request.full_url
        return Response()

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    assert enq.fetch_source_image(287679) == "data:image/png;base64,aW1n"
    assert seen["url"].endswith("/api/art/images/287679/file")


def test_fetch_source_image_still_refuses_missing_image(monkeypatch):
    monkeypatch.setattr(enq.core, "http_json", lambda *a, **k: (404, {"success": False}))
    with pytest.raises(RuntimeError, match="no imagePath"):
        enq.fetch_source_image(1)
