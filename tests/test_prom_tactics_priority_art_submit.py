"""Keep priority game art submissions ahead of unrelated long-running batches."""

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/auto-art-generate.yml"
TACTICS_LEDGER = (
    ROOT
    / "projects/every-villain-tactics/art/ONE-HIT-CREW-COMBAT-STATES-2026-11-22.yaml"
)
PROM_LEDGER = (
    ROOT
    / "projects/comet-city-academy/art/AUTHORED-RECRUITS-EMOTIONS-2026-11-22.yaml"
)


def test_priority_tactics_art_requests_are_private_and_unique():
    art = yaml.safe_load(TACTICS_LEDGER.read_text(encoding="utf-8"))
    assert art["auto_submit"] is True
    assert art["is_public"] is False
    assert art["project_slug"] == "every-villain-tactics"
    assert len(art["subjects"]) == 12
    assert len({entry["key"] for entry in art["subjects"]}) == 12
    assert len({entry["asset"] for entry in art["subjects"]}) == 12
    assert all(entry["lane"] == "krea2" for entry in art["subjects"])
