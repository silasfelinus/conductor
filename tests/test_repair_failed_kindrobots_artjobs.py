import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "repair_failed_kindrobots_artjobs.py"
spec = importlib.util.spec_from_file_location("repair_failed_kindrobots_artjobs", SCRIPT)
repair = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(repair)


def test_failure_diagnostic_is_prompt_free_and_bounded():
    job = {
        "id": 9000,
        "engine": "COMFY",
        "error": "x" * 1500,
        "payload": {"promptString": "SECRET PROMPT SHOULD NOT APPEAR"},
    }
    diagnostic = repair.failure_diagnostic(job)
    assert diagnostic.startswith("ArtJob 9000: engine=COMFY; error=")
    assert "SECRET PROMPT" not in diagnostic
    assert diagnostic.endswith("…")
    assert len(diagnostic) < repair.DIAGNOSTIC_ERROR_LIMIT + 100


def test_failure_diagnostic_collapses_error_whitespace():
    diagnostic = repair.failure_diagnostic(
        {"id": 9001, "engine": "COMFY", "error": "connection\n refused\t now"}
    )
    assert diagnostic == "ArtJob 9001: engine=COMFY; error=connection refused now"


def test_repair_reasons_remains_default_deny_for_unrelated_failure():
    job = {
        "id": 42,
        "engine": "COMFY",
        "error": "ComfyUI value_not_in_list",
        "payload": {
            "targetRepo": repair.KIND_ROBOTS_REPO,
            "imagePath": "public/images/example.webp",
            "promptString": "a clear illustration of a lighthouse",
        },
    }
    assert repair.repair_reasons(job) == []


def test_superseded_jobs_reads_ledger(tmp_path):
    ledger = tmp_path / "s.yaml"
    ledger.write_text("superseded:\n- id: 12\n  reason: re-run in round 2\n- id: '13'\n", encoding="utf-8")
    assert repair.superseded_jobs(ledger) == {12: "re-run in round 2", 13: "superseded"}
    assert repair.superseded_jobs(tmp_path / "missing.yaml") == {}


def test_repo_ledger_covers_croc_round_one():
    assert set(range(37646, 37652)) <= set(repair.superseded_jobs())


def test_stale_forum_cancel_reason_matches_incident_errors_only():
    sealed = {
        "id": 85432,
        "error": "A private forum picture did not pass validation.",
        "payload": {"promptString": "Private forum"},
    }
    assembled = {
        "id": 85616,
        "error": (
            "ArtJob validation failed before claim: Art prompt rejected by the prompt "
            'contract (1 violation): [assembled-copy] "l.." has a doubled full stop: '
            "two copy fields were pasted together."
        ),
    }
    later_same_error = {
        "id": 85999,
        "error": assembled["error"],
    }
    listed_but_other_error = {
        "id": 85432,
        "error": "ComfyUI value_not_in_list",
    }
    assert repair.stale_forum_cancel_reason(sealed) == repair.STALE_FORUM_CANCEL_REASON
    assert repair.stale_forum_cancel_reason(assembled) == repair.STALE_FORUM_CANCEL_REASON
    assert repair.stale_forum_cancel_reason(later_same_error) is None
    assert repair.stale_forum_cancel_reason(listed_but_other_error) is None
    diagnostic = repair.failure_diagnostic(assembled)
    assert "l.." in diagnostic
    assert "Private forum" not in repair.failure_diagnostic(sealed)


def test_live_repair_cancels_stale_forum_jobs_and_leaves_unknown_failures(monkeypatch, capsys):
    jobs = [
        {
            "id": 85432,
            "engine": "COMFY",
            "error": "A private forum picture did not pass validation.",
            "payload": {"promptString": "Private forum"},
        },
        {
            "id": 85616,
            "engine": "COMFY",
            "error": (
                "ArtJob validation failed before claim: Art prompt rejected by the prompt "
                'contract (1 violation): [assembled-copy] "l.." has a doubled full stop'
            ),
            "payload": {"promptString": "SECRET PROMPT SHOULD NOT APPEAR"},
        },
        {
            "id": 9002,
            "engine": "COMFY",
            "error": "ComfyUI value_not_in_list",
            "payload": {
                "targetRepo": repair.KIND_ROBOTS_REPO,
                "imagePath": "public/images/example.webp",
                "promptString": "a clear illustration of a lighthouse",
            },
        },
    ]
    posts = []

    def fake_http_json(method, url, body=None, timeout=60):
        posts.append((method, url, body))
        return 200, {
            "success": True,
            "data": {"cancelledCount": len(body["jobIds"]), "skippedCount": 0},
        }

    monkeypatch.setattr(repair, "failed_jobs", lambda: jobs)
    monkeypatch.setattr(repair.consumer, "http_json", fake_http_json)
    monkeypatch.setattr(repair.consumer, "KR_API_TOKEN", "x")
    monkeypatch.setattr(repair.sys, "argv", ["repair", "--live"])
    assert repair.main() == 0
    assert len(posts) == 1
    method, url, body = posts[0]
    assert method == "POST"
    assert url.endswith("/api/art/queue/cancel-failed")
    assert body["jobIds"] == [85432, 85616]
    assert "kind_robots#8079" in body["reason"]
    out = capsys.readouterr().out
    assert "SECRET PROMPT" not in out
    assert "Unhandled FAILED ArtJobs (1):" in out
    assert "ArtJob 9002:" in out
    assert "Cancelled 2/2 stale forum/film ArtJobs." in out


def test_dry_run_lists_stale_forum_cancels_without_posting(monkeypatch, capsys):
    jobs = [
        {
            "id": 85766,
            "engine": "COMFY",
            "error": (
                "ArtJob validation failed before claim: Art prompt rejected by the prompt "
                'contract (1 violation): [assembled-copy] "s.." has a doubled full stop'
            ),
        }
    ]
    posts = []

    def fake_http_json(method, url, body=None, timeout=60):
        posts.append((method, url, body))
        return 200, {"success": True}

    monkeypatch.setattr(repair, "failed_jobs", lambda: jobs)
    monkeypatch.setattr(repair.consumer, "http_json", fake_http_json)
    monkeypatch.setattr(repair.sys, "argv", ["repair"])
    assert repair.main() == 0
    assert posts == []
    out = capsys.readouterr().out
    assert "DRY RUN: 1 stale forum/film ArtJob(s) selected to cancel" in out
    assert "Pass --live to cancel these exact stale IDs." in out
