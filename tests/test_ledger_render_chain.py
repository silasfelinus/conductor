import pytest
import yaml

from scripts import enqueue_art_requests as enq

LANES = [
    {"key": "still", "engine": "krea2", "prompt": "prose"},
    {"key": "edit", "engine": "kontext", "prompt": "prose"},
    {"key": "clip", "engine": "wan", "prompt": "prose", "fps": 16, "output_format": "webp"},
]


def _ledger():
    def subject(key, lane, prose, **extra):
        return {"key": key, "lane": lane, "size": "640x640", "prompt_prose": prose, **extra}

    return {
        "round": "chain",
        "project_slug": "p",
        "lanes": LANES,
        "subjects": [
            subject("a", "still", "A brass lamp glows on a wooden desk beside a rainy window at dusk."),
            subject("b", "edit", "Morning sun pours across the desk and the lamp is dark.", source_from="a"),
            subject("a-to-b", "clip", "Rain eases and sunlight slides over the desk.",
                    source_from="a", last_from="b", duration=2),
        ],
    }


def _run(path, posted):
    def post(body):
        posted.append(body)
        return 200, {"data": {"jobId": 100 + len(posted)}}

    header, ledger = enq.load_ledger(path)
    return enq.submit(path, header, ledger, list(enq.iter_cells(ledger)), post=post,
                      fetch_source=lambda image_id: f"data:image/png;base64,{image_id}", live=False)


def _finish(path, key, lane, image_id):
    header, ledger = enq.load_ledger(path)
    subject = next(s for s in ledger["subjects"] if s["key"] == key)
    subject["art"] = {lane: {"status": "DONE", "art_image_id": image_id}}
    enq.save_ledger(path, header, ledger)


def test_each_run_submits_only_what_its_finished_sources_allow(tmp_path):
    path = tmp_path / "projects/p/art/CHAIN.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(_ledger(), sort_keys=False))
    posted = []

    assert _run(path, posted) == (1, 0), "waiting cells are not failures"
    assert _run(path, posted) == (0, 0)
    _finish(path, "a", "still", 11)
    assert _run(path, posted) == (1, 0), "the clip still waits for its last frame"
    assert posted[1]["sourceImageBase64"].endswith("11")
    _finish(path, "b", "edit", 22)
    assert _run(path, posted) == (1, 0)

    clip = yaml.safe_load(path.read_text())["subjects"][2]
    assert (clip["source_image_id"], clip["last_image_id"]) == (11, 22)
    assert [body["engine"] for body in posted] == ["krea2", "kontext", "wan"]


def test_a_misspelled_source_is_an_error_not_an_endless_wait():
    ledger = _ledger()
    ledger["subjects"][1]["source_from"] = "aa"
    with pytest.raises(ValueError, match="unknown subject"):
        enq.link_chain(ledger)
