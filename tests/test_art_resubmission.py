from pathlib import Path

from scripts import art_resubmission as resub

ROOT = resub.ROOT
PRIOR = ROOT / "projects/demo/art/CAST-ROUND-1.yaml"
NEW = ROOT / "projects/demo/art/REPAINT-ROUND-2.yaml"


def prior_round():
    return {
        "round": "demo-cast-1",
        "lanes": [{"key": "paint"}],
        "subjects": [
            {"key": "hero", "asset": "demo/cast/hero", "jobs": {"paint": 10},
             "art": {"paint": {"status": "DONE", "art_image_id": 99}}},
            {"key": "rival", "asset": "demo/cast/rival", "jobs": {"paint": 11},
             "art": {"paint": {"status": "FAILED"}}},
        ],
    }


def repaint(**extra):
    return {
        "round": "demo-repaint-2",
        "lanes": [{"key": "paint"}],
        "subjects": [
            {"key": "hero-v2", "asset": "demo/cast/hero"},
            {"key": "rival-v2", "asset": "demo/cast/rival"},
            {"key": "fresh", "asset": "demo/cast/newcomer"},
        ],
        **extra,
    }


def check(ledger):
    index = resub.rendered_index(ledgers=[(PRIOR, prior_round()), (NEW, ledger)])
    return resub.resubmission_problems(ledger, NEW, *index)


def test_unmarked_resubmission_of_done_asset_is_flagged():
    problems = check(repaint())
    assert len(problems) == 1
    assert "hero-v2 [paint]" in problems[0]
    assert "demo-cast-1" in problems[0]
    assert "supersedes_round" in problems[0]


def test_supersedes_round_marks_deliberate_new_direction():
    assert check(repaint(supersedes_round="demo-cast-1")) == []
    assert check(repaint(supersedes_round=["demo-cast-1"])) == []


def test_marker_for_other_round_still_flags_and_unknown_round_is_reported():
    problems = check(repaint(supersedes_round="demo-cast-9"))
    assert any("unknown round 'demo-cast-9'" in p for p in problems)
    assert any("hero-v2 [paint]" in p for p in problems)


def test_submitted_cells_and_failed_or_unrendered_assets_are_not_flagged():
    ledger = repaint()
    ledger["subjects"][0]["jobs"] = {"paint": 50}
    assert check(ledger) == []


def test_same_round_rerender_is_not_a_cross_round_duplicate():
    ledger = prior_round()
    ledger["subjects"].append({"key": "hero-reroll", "asset": "demo/cast/hero"})
    index = resub.rendered_index(ledgers=[(PRIOR, ledger)])
    assert resub.resubmission_problems(ledger, PRIOR, *index) == []


def test_other_project_assets_do_not_collide():
    other = Path(ROOT / "projects/elsewhere/art/REPAINT.yaml")
    ledger = repaint()
    index = resub.rendered_index(ledgers=[(PRIOR, prior_round()), (other, ledger)])
    assert resub.resubmission_problems(ledger, other, *index) == []


def test_subject_lane_restricts_cells():
    ledger = repaint()
    ledger["lanes"].append({"key": "sketch"})
    ledger["subjects"][0]["lane"] = "sketch"
    index = resub.rendered_index(ledgers=[(PRIOR, prior_round()), (NEW, ledger)])
    problems = resub.resubmission_problems(ledger, NEW, *index)
    assert [p.split(":")[0] for p in problems] == ["hero-v2 [sketch]"]
