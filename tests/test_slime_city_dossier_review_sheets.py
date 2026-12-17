"""Slime City dossier repaint review sheets: pick finished, unjudged renders only."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "projects/slime-city/art/build_dossier_review_sheets.py"
spec = importlib.util.spec_from_file_location("dossier_sheets", SCRIPT)
sheets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sheets)

LEDGER = """
round: test
lanes:
  - key: lane-a
subjects:
  - key: a-l1
    lane: lane-a
    asset: slime-city/cards/a
    current_image_id: 1
    art: {lane-a: {status: DONE, art_image_id: 101}}
  - key: b-l1
    lane: lane-a
    asset: slime-city/cards/b
    current_image_id: 2
    art: {lane-a: {status: PENDING}}
  - key: c-l2
    lane: lane-a
    asset: slime-city/evolutions/c@2
    current_image_id: 3
    art: {lane-a: {status: DONE, art_image_id: 103}}
"""


def test_only_done_renders_not_yet_judged(tmp_path):
    ledger = tmp_path / "ledger.yaml"
    ledger.write_text(LEDGER)
    curation = tmp_path / "curation.json"
    curation.write_text(json.dumps({"entries": [
        {"asset": "slime-city/cards/a", "imageId": 101, "verdict": "keep"},
    ]}))
    rows = sheets.pending_review(ledger, curation)
    assert [row["asset"] for row in rows] == ["slime-city/evolutions/c@2"]
    assert rows[0]["image_id"] == 103
    assert rows[0]["current_image_id"] == 3


def test_a_redo_rerender_shows_again(tmp_path):
    round_one = tmp_path / "round-1.yaml"
    round_one.write_text(LEDGER)
    round_two = tmp_path / "round-2.yaml"
    round_two.write_text("""
round: test-2
subjects:
  - key: a-l1-r2
    lane: lane-a
    asset: slime-city/cards/a
    current_image_id: 1
    art: {lane-a: {status: DONE, art_image_id: 201}}
""")
    curation = tmp_path / "curation.json"
    curation.write_text(json.dumps({"entries": [
        {"asset": "slime-city/cards/a", "imageId": 101, "verdict": "redo"},
        {"asset": "slime-city/evolutions/c@2", "imageId": 103, "verdict": "keep"},
    ]}))
    rows = sheets.pending_review([round_one, round_two], curation)
    assert [(row["asset"], row["image_id"]) for row in rows] == [
        ("slime-city/cards/a", 201)
    ]


def test_committed_curation_matches_the_ledgers():
    data = json.loads(sheets.CURATION.read_text())
    renders = {
        (row["asset"], row["image_id"]) for row in sheets.finished_cells()
    }
    seen = set()
    kept = set()
    for entry in data["entries"]:
        assert entry["verdict"] in {"keep", "redo"}, entry
        pair = (entry["asset"], entry["imageId"])
        assert pair not in seen, entry
        seen.add(pair)
        assert pair in renders, entry
        if entry["verdict"] == "keep":
            assert entry["asset"] not in kept, entry
            kept.add(entry["asset"])
