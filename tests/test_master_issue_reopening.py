"""Reopening a completed master issue follows explicit lifecycle changes."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from sync_playtest_master_issues import PREFIX, active_reopen_candidates, reopening_patch


def test_only_reactivated_roadmaps_with_work_are_candidates(tmp_path):
    overrides = {
        "active-build": {"status": "active"},
        "active-iteration": {"status": "active"},
        "human-only": {"status": "active"},
        "closed-polish": {"status": "playtest"},
        "cancelled": {"status": "active"},
    }
    tasks = {
        "active-build": "  - id: t-1\n    status: ready\n",
        "active-iteration": "  - id: t-1\n    status: ready\n    playtest_iteration: true\n",
        "human-only": "  - id: t-1\n    status: needs-human\n    gate_human: true\n    gate_reason: subjective-acceptance\n",
        "closed-polish": "  - id: t-1\n    status: ready\n    playtest_iteration: true\n",
        "cancelled": "  - id: t-1\n    status: cancelled\n",
    }
    masters = {}
    for number, (slug, task) in enumerate(tasks.items(), 1):
        path = tmp_path / slug / "roadmap.yaml"
        path.parent.mkdir()
        path.write_text("tasks:\n" + task)
        masters[slug] = f"https://github.com/silasfelinus/kind_robots/issues/{number}"
    assert active_reopen_candidates(overrides, masters, tmp_path) == [
        ("active-build", 1), ("active-iteration", 2),
    ]


def test_reopening_patch_preserves_unrelated_closures():
    flagged = PREFIX + "Roadmap"
    assert reopening_patch({"title": flagged, "state": "closed", "state_reason": "completed"}) == {
        "title": "Roadmap", "state": "open",
    }
    assert reopening_patch({"title": flagged, "state": "open"}) == {"title": "Roadmap"}
    assert reopening_patch({"title": flagged, "state": "closed", "state_reason": "not_planned"}) is None
    assert reopening_patch({"title": "Roadmap", "state": "closed", "state_reason": "completed"}) is None
