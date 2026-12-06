import importlib.util
import subprocess
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_roadmap_status_rollback.py"
SPEC = importlib.util.spec_from_file_location("check_roadmap_status_rollback", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


def roadmap(status, note="main note"):
    return {"project": "demo", "tasks": [
        {"id": "t-001", "status": status, "note": note},
        {"id": "t-002", "status": "ready", "note": "untouched"},
    ]}


def repo(tmp_path, base_status, head_status, head_note="main note", event=None, base_note="main note"):
    def run(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    run("init", "-q", "-b", "main")
    run("config", "user.email", "test@example.invalid")
    run("config", "user.name", "test")
    path = tmp_path / "projects" / "demo" / "roadmap.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(roadmap(base_status, base_note)))
    run("add", "-A")
    run("commit", "-qm", "base")
    path.write_text(yaml.safe_dump(roadmap(head_status, head_note)))
    if event:
        (tmp_path / "task-events").mkdir()
        (tmp_path / "task-events" / "e.yaml").write_text(yaml.safe_dump(event))
    run("add", "-A")
    run("commit", "-qm", "head")
    return tmp_path


def test_transition_rules():
    assert MODULE.is_rollback("review", "claimed")
    assert MODULE.is_rollback("done", "ready")
    assert MODULE.is_rollback("claimed", "ready")
    assert MODULE.is_rollback("done", "needs-human")
    assert not MODULE.is_rollback("claimed", "review")
    assert not MODULE.is_rollback("review", "done")
    assert not MODULE.is_rollback("ready", "claimed")
    assert not MODULE.is_rollback("review", "needs-human")
    assert not MODULE.is_rollback("blocked", "ready")
    assert not MODULE.is_rollback("done", "cancelled")


def test_stale_branch_review_to_claimed_fails_and_reports_dropped_note(tmp_path):
    root = repo(tmp_path, "review", "claimed", head_note="main", base_note="main note grew")
    findings = MODULE.run("HEAD~1", root)
    assert len(findings) == 1
    assert "demo/t-001: status review -> claimed" in findings[0]
    assert "dropped" in findings[0]


def test_forward_transition_passes(tmp_path):
    root = repo(tmp_path, "claimed", "review", head_note="main note plus handoff")
    assert MODULE.run("HEAD~1", root) == []


def test_task_event_in_same_pr_explains_rollback(tmp_path):
    event = {"version": 1, "project": "demo", "task": "t-001", "operation": "ready", "note": "partial"}
    root = repo(tmp_path, "done", "ready", event=event)
    assert MODULE.run("HEAD~1", root) == []


def test_rollback_with_rewritten_closeout_note_passes(tmp_path):
    root = repo(tmp_path, "claimed", "ready", head_note="kind_robots#1 merged; remaining scope returned to ready.")
    assert MODULE.run("HEAD~1", root) == []


def test_rollback_that_keeps_main_note_and_appends_reason_passes(tmp_path):
    root = repo(tmp_path, "review", "ready", head_note="main note\n\nIntent audit returned it to ready: idle claim.")
    assert MODULE.run("HEAD~1", root) == []


def test_rollback_with_unchanged_note_still_fails(tmp_path):
    root = repo(tmp_path, "review", "claimed", head_note="main note")
    findings = MODULE.run("HEAD~1", root)
    assert len(findings) == 1 and "dropped" not in findings[0]


def test_event_for_other_task_does_not_explain(tmp_path):
    event = {"version": 1, "project": "demo", "task": "t-002", "operation": "ready", "note": "x"}
    root = repo(tmp_path, "done", "ready", event=event)
    assert len(MODULE.run("HEAD~1", root)) == 1


def test_main_returns_nonzero_on_rollback(tmp_path, monkeypatch):
    root = repo(tmp_path, "done", "ready")
    monkeypatch.setattr(MODULE, "ROOT", root)
    monkeypatch.setattr(MODULE, "run", lambda base: MODULE.find_rollbacks(
        "demo", roadmap("done"), roadmap("ready"), set()))
    assert MODULE.main(["--base", "HEAD~1"]) == 1
