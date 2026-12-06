"""Opt-in main-game-standard evidence for playtest handoff (conductor/t-218)."""
from pathlib import Path

import yaml

from scripts.playtest_readiness import MIN_ACHIEVEMENTS, game_standard_errors
from scripts.sync_playtest_master_issues import eligible_issues

COMPLETE = {
    "sidebar_entry": "components/tutorial/sidebar/game.ts",
    "delivered_art": ["https://cdn.example/game/hero.webp", "/images/game/title.png"],
    "endings": 3,
    "achievements": 12,
    "save_store_key": "game-save-v1",
}
ISSUE = {"game": "https://github.com/silasfelinus/kind_robots/issues/123"}


def test_absent_block_is_opt_out():
    assert game_standard_errors({"tasks": []}) == []


def test_complete_evidence_passes():
    assert game_standard_errors({"game_standard": dict(COMPLETE)}) == []


def test_missing_and_empty_evidence_is_named():
    errors = game_standard_errors({"game_standard": {"sidebar_entry": "x", "delivered_art": []}})
    assert errors == [
        "game_standard evidence missing: delivered_art, endings, achievements, save_store_key"
    ]


def test_non_mapping_block_is_rejected():
    assert game_standard_errors({"game_standard": ["x"]}) == [
        "game_standard must be a mapping of evidence fields"
    ]


def test_placeholder_values_are_rejected():
    block = {
        **COMPLETE,
        "sidebar_entry": "   ",
        "delivered_art": ["hero.webp", "icon.svg?v=2"],
        "endings": 0,
        "achievements": True,
        "save_store_key": 7,
    }
    errors = game_standard_errors({"game_standard": block})
    assert "game_standard.sidebar_entry must be a tutorial sidebar path" in errors
    assert "game_standard.save_store_key must be a non-empty string" in errors
    assert any("not SVG: icon.svg?v=2" in error for error in errors)
    assert "game_standard.endings must be a positive integer count" in errors
    assert any(error.startswith("game_standard.achievements must be at least 12") for error in errors)


def test_achievement_minimum_and_documented_exception():
    short = {**COMPLETE, "achievements": MIN_ACHIEVEMENTS - 1}
    assert game_standard_errors({"game_standard": short})
    excepted = {**short, "achievements_exception": "Silas 2026-11-11 PT: puzzle box uses 6"}
    assert game_standard_errors({"game_standard": excepted}) == []
    assert game_standard_errors({"game_standard": {**excepted, "achievements": 0}})


def _write(tmp_path: Path, game_standard: dict | None) -> None:
    game = tmp_path / "game"
    game.mkdir(exist_ok=True)
    data = {"tasks": [{"id": "t-001", "status": "done"}]}
    if game_standard is not None:
        data["game_standard"] = game_standard
    (game / "roadmap.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")


def test_evidence_gap_holds_only_that_handoff_without_failing_sync(tmp_path, capsys):
    _write(tmp_path, {**COMPLETE, "endings": None})
    issues, errors = eligible_issues({"game": {"status": "playtest"}}, ISSUE, tmp_path)
    assert issues == []
    assert errors == []
    assert "PLAYTEST HANDOFF HELD game: game_standard evidence missing: endings" in capsys.readouterr().err


def test_complete_evidence_handoff_proceeds(tmp_path):
    _write(tmp_path, dict(COMPLETE))
    assert eligible_issues({"game": {"status": "playtest"}}, ISSUE, tmp_path) == ([("game", 123)], [])
