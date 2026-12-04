"""The default selector output is compact; --full keeps every field."""
from scripts import select_role


def _task(n):
    return {
        "project": "p",
        "task_id": f"t-{n:03d}",
        "title": f"Task {n}",
        "roadmap_path": "projects/p/roadmap.yaml",
        "role_hint": "developer",
        "audit_candidate": None,
    }


def test_compact_result_drops_empty_and_repeated_fields():
    tasks = [_task(n) for n in range(1, 10)]
    full = {
        "role": "worker",
        "reason": "ready task",
        "underlying_role": "worker",
        "underlying_reason": "ready task",
        "red_stale_pr_count": 0,
        "red_stale_prs": [],
        "stranded_branch_count": 1,
        "stranded_branches": [{"repo": "o/r", "branch": "b", "stale_hours": None}],
        "semantic_intent_review_due": False,
        "site_audit_days_since": 0,
        "ready_task": tasks[0],
        "ready_tasks": tasks,
        "github_api_unreachable": False,
    }

    out = select_role.compact_result(full)

    assert out["role"] == "worker" and "underlying_role" not in out
    assert "red_stale_pr_count" not in out and "red_stale_prs" not in out
    assert out["stranded_branch_count"] == 1
    assert out["stranded_branches"] == [{"repo": "o/r", "branch": "b"}]
    assert "semantic_intent_review_due" not in out
    assert out["site_audit_days_since"] == 0
    assert "github_api_unreachable" not in out
    assert out["ready_task"]["task_id"] == "t-001"
    assert "roadmap_path" not in out["ready_task"]
    assert [t["task_id"] for t in out["ready_tasks"]] == [f"t-{n:03d}" for n in range(2, 7)]
    assert out["more_ready_tasks"] == 3
    # The unabridged result is untouched for --full callers.
    assert full["ready_tasks"][0]["roadmap_path"] == "projects/p/roadmap.yaml"


def test_compact_result_keeps_divergent_underlying_role():
    out = select_role.compact_result(
        {"role": "reviewer-uncertain", "reason": "api down", "underlying_role": "worker", "underlying_reason": "ready"}
    )
    assert out["underlying_role"] == "worker"
    assert out["underlying_reason"] == "ready"
