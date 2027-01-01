from datetime import datetime, timedelta, timezone
from pathlib import Path
from io import BytesIO
import json
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from project_progress_history import history, rolling_cutoffs, select_game_masters, task_counts
from build_digest_email_v2_impl import project_progress_history_section


def test_counts_exclude_recurring_and_cancelled():
    assert task_counts({"tasks": [
        {"status": "done"}, {"status": "review"},
        {"status": "done", "recurring": True}, {"status": "cancelled"},
    ]}) == {"done": 1, "total": 2}


def test_missing_history_is_not_zero(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.email", "test@example.org"], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.name", "Test"], check=True)
    path = tmp_path / "projects" / "game" / "roadmap.yaml"
    path.parent.mkdir(parents=True)
    path.write_text("tasks:\n  - status: done\n  - status: ready\n")
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "commit", "-qm", "test"], check=True)
    result = history(tmp_path, days=1, now=datetime.now(ZoneInfo("America/Los_Angeles")))
    assert result["series"]["game"] == [None, {"done": 1, "total": 2}]


def test_email_uses_actual_points_and_archive_link():
    html = project_progress_history_section({
        "status": "ready", "dates": ["2026-11-18", "2026-11-25"],
        "series": {"game": [{"done": 2, "total": 4}, {"done": 3, "total": 4}]},
        "masters": {"game": "https://github.com/example/repo/issues/1"},
    })
    assert "50%" in html and "75%" in html and "+1" in html
    assert "/admin/dead-air" in html
    assert "unavailable" in project_progress_history_section(None)


def test_rolling_cutoffs_use_elapsed_hours_across_dst():
    now = datetime(2026, 11, 2, 9, 30, tzinfo=ZoneInfo("America/Los_Angeles"))
    cutoffs = rolling_cutoffs(now, days=3)
    assert cutoffs[-1] == now.astimezone(timezone.utc)
    assert all(b - a == timedelta(hours=24) for a, b in zip(cutoffs, cutoffs[1:]))
    assert cutoffs[0].astimezone(ZoneInfo("America/Los_Angeles")).hour == 10


def test_closed_unfinished_active_and_playtest_games_still_included(tmp_path):
    (tmp_path / "project-overrides.yaml").write_text(
        "overrides:\n  - slug: kr-arcade\n    status: active\n"
        "  - slug: finished-game\n    status: playtest\n"
        "  - slug: slime-city\n    status: playtest\n"
        "  - slug: paused-game\n    status: paused\n"
    )
    path = tmp_path / "projects" / "kr-arcade" / "roadmap.yaml"
    path.parent.mkdir(parents=True)
    path.write_text("tasks:\n  - status: done\n  - status: ready\n")
    for slug, content in (
        ("finished-game", "tasks:\n  - status: done\n  - status: cancelled\n  - status: ready\n    recurring: true\n"),
        ("slime-city", "tasks:\n  - status: done\n  - status: waiting\n"),
        ("paused-game", "tasks:\n  - status: ready\n"),
    ):
        path = tmp_path / "projects" / slug / "roadmap.yaml"
        path.parent.mkdir(parents=True)
        path.write_text(content)
    index = {
        "kr-arcade": "https://github.com/example/repo/issues/1",
        "finished-game": "https://github.com/example/repo/issues/2",
        "open-game": "https://github.com/example/repo/issues/3",
        "slime-city": "https://github.com/example/repo/issues/4",
        "paused-game": "https://github.com/example/repo/issues/5",
    }
    assert select_game_masters(tmp_path, index, {("example", "repo", 3)}) == {
        slug: index[slug] for slug in ("kr-arcade", "open-game", "slime-city")
    }


def test_malformed_historical_blob_does_not_erase_other_games(tmp_path, capsys):
    def run(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)

    run("init", "-q")
    run("config", "user.email", "test@example.org")
    run("config", "user.name", "Test")
    for slug, content in (
        ("broken", "project: broken\n- id: t-001\n"),
        ("healthy", "tasks:\n  - status: done\n  - status: ready\n"),
    ):
        path = tmp_path / "projects" / slug / "roadmap.yaml"
        path.parent.mkdir(parents=True)
        path.write_text(content)
    run("add", ".")
    run("commit", "-qm", "test")
    result = history(tmp_path, days=0, now=datetime.now(timezone.utc), rolling=True)
    assert result["series"]["broken"] == [None]
    assert result["series"]["healthy"] == [{"done": 1, "total": 2}]
    assert "invalid roadmap projects/broken/roadmap.yaml" in capsys.readouterr().err


def test_status_digest_and_history_share_actual_completion():
    from scripts.build_status import compute_progress
    from scripts.build_digest import progress
    from project_progress_history import task_completion_percent

    milestones = [
        {"weight": 20, "status": "done"},
        {"weight": 80, "status": "in-progress"},
    ]
    tasks = (
        [{"status": "done"}] * 9
        + [{"status": "ready"}] * 12
        + [{"status": "done", "recurring": True}, {"status": "cancelled"}]
    )
    assert task_counts({"tasks": tasks}) == {"done": 9, "total": 21}
    assert task_completion_percent(tasks) == 42.9
    assert compute_progress(milestones, tasks) == progress(milestones, tasks) == 42.9
    for status in ("waiting", "claimed", "review", "blocked", "needs-human"):
        assert compute_progress(milestones, [{"status": status}]) == 0.0
    assert progress(milestones, []) == 0.0
    assert progress(milestones, [{"status": "done"}]) == 100.0


def test_rolling_only_preserves_calendar_and_valid_cache_on_filter_failure(tmp_path, monkeypatch):
    import project_progress_history as module
    calendar = tmp_path / "project-progress-history.json"
    cache = tmp_path / "project-progress-rolling.json"
    calendar.write_text("calendar")
    cache.write_text("previous verified rolling")
    calls = []
    def fake_history(root, **kwargs):
        calls.append(kwargs)
        return {"series": {"kind-radio": [{"done": 7, "total": 18}]}}
    monkeypatch.setattr(module, "history", fake_history)
    def unavailable(root, rolling_series):
        raise OSError("temporary GitHub outage")
    monkeypatch.setattr(module, "open_game_masters", unavailable)
    module.write_journal_snapshots(tmp_path, rolling_only=True)
    assert calendar.read_text() == "calendar"
    assert cache.read_text() == "previous verified rolling"
    assert len(calls) == 1 and calls[0]["rolling"] is True
    monkeypatch.setattr(module, "open_game_masters", lambda root, rolling_series: {"kind-radio": "issue"})
    module.write_journal_snapshots(tmp_path, rolling_only=True)
    assert '"status":"ready"' in cache.read_text()
    assert '"kind-radio"' in cache.read_text()
    assert calendar.read_text() == "calendar"


def test_journal_counts_separate_verdicts_and_post_handoff_iterations():
    from project_progress_history import journal_task_counts

    roadmap = {"tasks": [
        {"status": "done"},
        {"status": "needs-human", "gate_human": True, "gate_reason": "subjective-acceptance"},
        {"status": "needs-human", "gate_human": True, "gate_reason": "publish"},
        {"status": "ready", "playtest_iteration": True},
        {"status": "ready", "recurring": True},
        {"status": "cancelled"},
    ]}
    assert journal_task_counts(roadmap) == {"done": 1, "total": 1}
    assert journal_task_counts(roadmap, include_iterations=True) == {"done": 1, "total": 2}


def test_journal_only_open_unfinished_and_recently_graduated(tmp_path):
    from project_progress_history import select_journal_masters

    statuses = {
        "old": "playtest", "new": "playtest", "mismatch": "active",
        "open": "active", "retired": "retired", "unknown": "playtest",
    }
    (tmp_path / "project-overrides.yaml").write_text(
        "overrides:\n" + "".join(
            f"  - slug: {slug}\n    status: {status}\n" for slug, status in statuses.items()
        )
    )
    index = {slug: f"https://github.com/example/repo/issues/{i}"
             for i, slug in enumerate(statuses, 1)}
    partial = {"done": 1, "total": 2}
    complete = {"done": 2, "total": 2}
    series = {
        "old": [complete, complete], "new": [partial, complete],
        "mismatch": [partial, partial], "open": [partial, partial],
        "retired": [partial, complete], "unknown": [None, None],
    }
    assert select_journal_masters(tmp_path, index, {("example", "repo", 4)}, series) == {
        slug: index[slug] for slug in ("new", "mismatch", "open", "unknown")
    }

def test_master_lookup_uses_full_index_across_repos_and_ignores_pull_requests(
    tmp_path, monkeypatch,
):
    import project_progress_history as module

    index = {
        "closed-twin": "https://github.com/SilasFelinus/Conductor/issues/42",
        "open-robot": "https://github.com/silasfelinus/kind_robots/issues/42",
        "open-conductor": "https://github.com/silasfelinus/conductor/issues/77",
        "not-an-issue": "https://github.com/silasfelinus/conductor/issues/80",
        "paused": "https://github.com/silasfelinus/kind_robots/issues/81",
    }
    (tmp_path / "docs/agents").mkdir(parents=True)
    (tmp_path / "docs/agents/master-issues.yaml").write_text(
        json.dumps({"master_issues": index})
    )
    (tmp_path / "project-overrides.yaml").write_text(json.dumps({"overrides": [
        {"slug": slug, "status": "paused" if slug == "paused" else "finished"}
        for slug in index
    ]}))
    responses = {
        ("conductor", 1): (
            [{"number": 80, "pull_request": {}}, {"number": 84}] +
            [{"number": number} for number in range(100, 198)]
        ),
        ("conductor", 2): [{"number": 77, "labels": []}],
        ("kind_robots", 1): [{"number": 42}, {"number": 81}],
    }
    calls = []

    def urlopen(url, *, timeout):
        assert timeout == 12
        repo, query = url.split("/issues?")
        calls.append(url)
        assert query.startswith("state=open&per_page=100&page=")
        key = repo.rsplit("/", 1)[-1], int(query.rsplit("=", 1)[-1])
        return BytesIO(json.dumps(responses[key]).encode())

    monkeypatch.setattr(module.urllib.request, "urlopen", urlopen)
    expected = {slug: index[slug] for slug in ("open-conductor", "open-robot")}
    assert module.open_game_masters(tmp_path, {}) == expected
    assert len(calls) == 3
    assert module.open_game_masters(tmp_path) == {**expected, "paused": index["paused"]}
    assert len(calls) == 6


def test_other_repository_failure_never_replaces_verified_journal_cache(
    tmp_path, monkeypatch,
):
    import project_progress_history as module

    (tmp_path / "docs/agents").mkdir(parents=True)
    (tmp_path / "docs/agents/master-issues.yaml").write_text(json.dumps({
        "master_issues": {
            "game": "https://github.com/silasfelinus/conductor/issues/1",
            "other": "https://github.com/silasfelinus/kind_robots/issues/1",
        },
    }))
    path = tmp_path / "project-progress-rolling.json"
    verified = '{"status":"ready","series":{"game":[{"done":2,"total":3}]}}\n'
    path.write_text(verified)
    monkeypatch.setattr(module, "history", lambda *args, **kwargs: {"series": {}})

    def urlopen(url, *, timeout):
        if "/conductor/" in url:
            return BytesIO(b'[{"number":1}]')
        raise OSError("second repository failed")

    monkeypatch.setattr(module.urllib.request, "urlopen", urlopen)
    module.write_journal_snapshots(tmp_path, rolling_only=True)
    assert path.read_text() == verified
