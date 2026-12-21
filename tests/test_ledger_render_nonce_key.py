"""A ledger cell's render_nonce makes a new request key, so a cancelled cell can render again."""
from scripts.art_request_key import ledger_cell_key

LANE = {"key": "wan-clips", "engine": "wan", "fps": 16, "output_format": "webp"}
SUBJECT = {
    "key": "deepheart-loading-drowned-tide-a-to-b", "seed": 98392, "size": "640x640", "duration": 2,
    "source_image_id": 290468, "last_image_id": 290566, "prompt_prose": "Water wells up between the floor stones.",
}
PATH = "projects/deepheart/art/LOADING-LOOPS-3.yaml"


def test_key_without_nonce_is_unchanged_by_curation_fields():
    plain = ledger_cell_key(PATH, LANE, SUBJECT)
    assert plain == ledger_cell_key(PATH, LANE, {**SUBJECT, "notes": "anything", "priority": 1})


def test_render_nonce_changes_the_key():
    plain = ledger_cell_key(PATH, LANE, SUBJECT)
    bumped = ledger_cell_key(PATH, LANE, {**SUBJECT, "render_nonce": "2026-12-20-requeue"})
    assert bumped != plain
    assert bumped == ledger_cell_key(PATH, LANE, {**SUBJECT, "render_nonce": "2026-12-20-requeue"})
