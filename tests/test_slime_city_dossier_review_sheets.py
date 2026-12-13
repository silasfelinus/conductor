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


def test_committed_curation_matches_the_ledger():
    data = json.loads(sheets.CURATION.read_text())
    assets = {row["asset"]: row["image_id"] for row in sheets.finished_cells()}
    seen = set()
    for entry in data["entries"]:
        assert entry["verdict"] in {"keep", "redo"}, entry
        assert entry["asset"] not in seen, entry
        seen.add(entry["asset"])
        assert assets.get(entry["asset"]) == entry["imageId"], entry
