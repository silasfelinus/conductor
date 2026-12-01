"""Receipt, privacy and automation contracts for private Prom art candidates."""
from pathlib import Path

import yaml

from scripts.verify_prom_tactics_media import candidates

ROOT = Path(__file__).resolve().parents[1]
ASHA = ROOT / (
    "projects/comet-city-academy/art/CANON-ASHA-FOUR-ARM-REPAINT-2026-11-21.yaml"
)
CORRECTIONS = ROOT / (
    "projects/comet-city-academy/art/CANON-OUTCOME-CORRECTIONS-2026-11-22.yaml"
)
LATE_PAINTINGS = ROOT / (
    "projects/comet-city-academy/art/LATE-LOCATIONS-AND-FINALES-2026-11-29.yaml"
)
SOCIAL_PAINTINGS = ROOT / (
    "projects/comet-city-academy/art/SOCIAL-MILESTONES-2026-11-30.yaml"
)
CONTEXT_REPLACEMENTS = ROOT / (
    "projects/comet-city-academy/art/CANON-CONTEXT-REPLACEMENTS-2026-11-30.yaml"
)
WORKFLOW = ROOT / ".github/workflows/prom-canon-candidate-media-proof.yml"


def test_four_asha_repaints_are_done_candidates_not_shipped_art():
    records = candidates([ASHA])
    assert yaml.safe_load(ASHA.read_text())["is_public"] is False
    assert [(item["job_id"], item["image_id"]) for item in records] == [
        (76529, 278466),
        (76530, 278467),
        (76531, 278468),
        (76532, 278469),
    ]
    assert all(not item["reviewed"] for item in records)
    assert all(
        item["asset"].startswith("comet-city-academy/identities/mutant-discipline/repaint/")
        for item in records
    )


def test_six_corrective_receipts_are_not_auto_approved():
    records = candidates([CORRECTIONS])
    assert yaml.safe_load(CORRECTIONS.read_text())["is_public"] is False
    assert [(item["job_id"], item["image_id"]) for item in records] == [
        (76593, 278587),
        (76594, 278588),
        (76595, 278589),
        (76596, 278590),
        (76597, 278591),
        (76598, 278592),
    ]
    assert all(not item["reviewed"] for item in records)
    assert len({item["asset"] for item in records}) == 6


def test_nineteen_social_receipts_match_unique_private_scene_keys():
    records = candidates([SOCIAL_PAINTINGS])
    assert yaml.safe_load(SOCIAL_PAINTINGS.read_text())["is_public"] is False
    assert [(item["job_id"], item["image_id"]) for item in records] == [
        (79819 + index, 283262 + index) for index in range(19)
    ]
    keys = {item["asset"] for item in records}
    assert len(keys) == 19
    assert sum(key.endswith("/date") for key in keys) == 8
    assert sum(key.endswith("/sidekick") for key in keys) == 7
    assert sum("/triads/" in key for key in keys) == 4
    assert all(not item["reviewed"] for item in records)


def test_final_context_replacements_preserve_exact_private_slots():
    records = candidates([CONTEXT_REPLACEMENTS])
    assert yaml.safe_load(CONTEXT_REPLACEMENTS.read_text())["is_public"] is False
    assert [(item["job_id"], item["image_id"], item["asset"]) for item in records] == [
        (80017, 283409, "comet-city-academy/identities/accident-fire/hero"),
        (80018, 283410, "comet-city-academy/identities/mutant-earth/student"),
    ]
    assert all(not item["reviewed"] for item in records)


def test_private_candidate_proof_fetches_source_and_exact_game_path():
    source = WORKFLOW.read_text()
    workflow = yaml.safe_load(source)
    events = workflow.get("on", workflow.get(True, {}))
    assert "workflow_dispatch" in events
    assert "push" in events
    for ledger in (ASHA, CORRECTIONS, LATE_PAINTINGS, SOCIAL_PAINTINGS, CONTEXT_REPLACEMENTS):
        relative = str(ledger.relative_to(ROOT))
        assert relative in events["push"]["paths"]
    assert workflow["permissions"] == {"contents": "write"}
    steps = workflow["jobs"]["verify-private-candidates"]["steps"]
    commands = "\n".join(step.get("run", "") for step in steps)
    assert (
        workflow["jobs"]["verify-private-candidates"]["env"]["KR_API_TOKEN"]
        == "${{ secrets.KR_API_TOKEN }}"
    )
    helper = ROOT / "scripts/prove_private_media_ledgers.py"
    helper_text = helper.read_text()
    assert "scripts/prove_private_media_ledgers.py" in commands
    assert str(ASHA.relative_to(ROOT)) + ":4" in commands
    assert str(CORRECTIONS.relative_to(ROOT)) + ":6" in commands
    assert str(LATE_PAINTINGS.relative_to(ROOT)) + ":16" in commands
    assert str(SOCIAL_PAINTINGS.relative_to(ROOT)) + ":19" in commands
    assert str(CONTEXT_REPLACEMENTS.relative_to(ROOT)) + ":2" in commands
    assert commands.count("--write-evidence --require-private") == 5
    assert commands.count("--checkpoint-message") == 5
    assert "verify_prom_tactics_media.py" in helper_text
    assert "verify_tactics_runtime_media.py" in helper_text
    assert "scripts/checkpoint_art_state.sh" in helper_text
    assert "PRIVATE_POLICY_VERIFIED=" in helper_text
    assert "isPublic" in helper_text
    assert "upload-artifact" not in source
    assert "art/enqueue" not in source
