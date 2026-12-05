"""Tests for scripts/select_role.py (conductor/t-026, extended, cross-repo,
+ weekly site audit, + green non-worker/* PR reviewer check).

select_role.py composes seven signals (open worker/* branches, green non-
worker/* PRs past a grace period, red+stale open PRs, stranded branches, an
overdue weekly site audit, ready tasks) into one role recommendation, in
priority order, so a session decides its own role on arrival instead of
following a trigger label that may not match what the repos actually need.

The reviewer signal isn't only ever a worker/* branch (conductor/t-083): a
fully-green, reversible PR opened from a claude/* branch is just as
reviewable, so find_reviewable_claude_prs() flags it once its CI is green
and it's sat untouched past --pr-grace-minutes.

pr-medic and branch-medic cover BOTH silasfelinus/conductor (via fast local
git, through branch_janitor.py) and silasfelinus/kind_robots (via the GitHub
API, since a session running this script has no guaranteed local kind_robots
checkout) — "it's a conductor agent doing it" doesn't mean it only watches
its own repo.

site-auditor folds projects/global-ui/SITE-AUDIT-AGENT.md's weekly audit into
this same self-assigning system instead of needing its own dedicated,
separately-approved Claude Code Remote Trigger (global-ui/t-016) — it rides
whichever trigger fires next, as long as this script runs first.
"""

import contextlib
import py_compile
import urllib.error
from datetime import date, datetime, timezone
from pathlib import Path
from unittest import mock

import pytest

import scripts.select_role as select_role

REAL_FIND_ART_QUEUE_FAILURES = select_role.find_art_queue_failures


ROOT = Path(__file__).resolve().parents[1]
SELECT_ROLE = ROOT / "scripts" / "select_role.py"

EMPTY_QUEUE = {"ready_task": None, "projects_with_ready_tasks": [], "projects_needing_human": []}
SOME_READY_TASK = {
    "ready_task": {"project": "some-project", "task_id": "t-002", "title": "x"},
    "projects_with_ready_tasks": ["some-project"],
    "projects_needing_human": [],
}
AUDIT_NOT_OVERDUE = {"overdue": False, "last_report": "AUDIT-REPORT-2026-07-24.md", "days_since": 1}
AUDIT_OVERDUE = {"overdue": True, "last_report": "AUDIT-REPORT-2026-07-01.md", "days_since": 25}
AUDIT_NEVER_RUN = {"overdue": True, "last_report": None, "days_since": None}


def _patched(
    remote_worker_branches=(),
    reviewable_claude_prs=(),
    failing_scheduled_workflows=(),
    red_stale_prs=(),
    stranded_branches=(),
    audit_status=None,
    queue_summary=None,
    daily_commitments=(),
    stale_recurring_tasks=(),
    gate_triage_findings=(),
    art_queue_failures=(),
):
    """One combined patch context covering all eight signals, each defaulted
    to "nothing found"/"not overdue" and overridden per-test — keeps each
    test asserting only the signal(s) it's actually about."""
    return (
        mock.patch.object(select_role.run_reviewer, "refresh_remotes"),
        mock.patch.object(
            select_role.run_reviewer, "remote_worker_branches", return_value=list(remote_worker_branches)
        ),
        mock.patch.object(
            select_role,
            "split_pending_worker_reviews",
            side_effect=lambda branches, _repo, _token: (branches, []),
        ),
        mock.patch.object(
            select_role, "find_reviewable_claude_prs", return_value=list(reviewable_claude_prs)
        ),
        mock.patch.object(
            select_role, "find_failing_scheduled_workflows", return_value=list(failing_scheduled_workflows)
        ),
        mock.patch.object(select_role, "find_red_stale_prs", return_value=list(red_stale_prs)),
        mock.patch.object(select_role, "find_stranded_branches", return_value=list(stranded_branches)),
        mock.patch.object(select_role, "site_audit_status", return_value=audit_status or AUDIT_NOT_OVERDUE),
        mock.patch.object(
            select_role.run_worker, "build_queue_summary", return_value=queue_summary or EMPTY_QUEUE
        ),
        mock.patch.object(select_role.run_worker, "load_roadmaps", return_value=[]),
        mock.patch.object(
            select_role, "find_due_daily_commitments", return_value=list(daily_commitments)
        ),
        mock.patch.object(
            select_role, "find_stale_recurring_tasks", return_value=list(stale_recurring_tasks)
        ),
        mock.patch.object(
            select_role, "find_gate_triage_findings", return_value=list(gate_triage_findings)
        ),
        mock.patch.object(
            select_role, "find_art_queue_failures", return_value=list(art_queue_failures)
        ),
        mock.patch.object(
            select_role, "semantic_intent_review_status",
            return_value={"due": False, "upcoming": False, "last_report": "INTENT-AUDIT-2026-10-10.md"},
        ),
    )


@pytest.fixture(autouse=True)
def _no_live_art_queue_health():
    # ops/art-queue-health.yaml is rewritten by every art run; never let its live
    # contents decide a role in a test that is about some other signal.
    # Same for ops/unrecorded-art.yaml and the RECOVERED-<date>.yaml ledgers on main,
    # and for ops/art-choices.yaml.
    with mock.patch.object(select_role, "find_art_queue_failures", return_value=[]), \
            mock.patch.object(select_role, "find_unrecorded_art_items", return_value=[]), \
            mock.patch.object(select_role, "find_art_choice_items", return_value=[]):
        yield


@contextlib.contextmanager
def _apply(patches):
    with contextlib.ExitStack() as stack:
        for patch in patches:
            stack.enter_context(patch)
        yield


def test_script_compiles():
    py_compile.compile(str(SELECT_ROLE), doraise=True)


def test_default_repos_include_kind_robots():
    """The whole point of the 2026-07-26 extension: pr-medic/branch-medic
    aren't conductor-only by default."""
    assert "silasfelinus/conductor" in select_role.DEFAULT_REPOS
    assert "silasfelinus/kind_robots" in select_role.DEFAULT_REPOS


def test_semantic_review_approaching_takes_agent_role_before_regular_backlog():
    with _apply(_patched(queue_summary=SOME_READY_TASK, daily_commitments=[
        {"project": "animation-manager", "task_id": "t-007"},
    ])):
        with mock.patch.object(select_role, "semantic_intent_review_status", return_value={
            "due": False, "upcoming": True, "last_report": "INTENT-AUDIT-2026-10-10.md",
        }):
            result = select_role.select_role()

    assert result["role"] == "roadmap-intent-auditor"
    assert result["playbook"] == "projects/conductor/OVERSIGHT-AGENT.md"
    assert result["semantic_intent_review_upcoming"] is True
    assert result["semantic_intent_review_last_report"] == "INTENT-AUDIT-2026-10-10.md"


def test_due_semantic_review_remains_agent_work_not_ordinary_worker():
    with _apply(_patched(queue_summary=SOME_READY_TASK)):
        with mock.patch.object(select_role, "semantic_intent_review_status", return_value={
            "due": True, "upcoming": False, "last_report": "INTENT-AUDIT-2026-10-07.md",
        }):
            result = select_role.select_role()
    assert result["role"] == "roadmap-intent-auditor"
    assert result["semantic_intent_review_due"] is True


def test_active_pr_repair_preempts_semantic_review_approaching():
    with _apply(_patched(remote_worker_branches=[{"branch": "worker/inflight"}])):
        with mock.patch.object(select_role, "semantic_intent_review_status", return_value={
            "due": False, "upcoming": True, "last_report": "INTENT-AUDIT-2026-10-10.md",
        }):
            result = select_role.select_role()
    assert result["role"] == "reviewer"
    assert result["semantic_intent_review_upcoming"] is True


def test_pending_worker_pr_allows_independent_content_task():
    """The selector must not spend a whole session watching queued CI."""
    pending = [{"branch": "worker/game-1", "pr_number": 42, "ci_state": "pending"}]
    with _apply(_patched(
        remote_worker_branches=[{"branch": "worker/game-1"}],
        queue_summary=SOME_READY_TASK,
    )):
        with mock.patch.object(
            select_role, "split_pending_worker_reviews", return_value=([], pending)
        ):
            result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "worker"
    assert result["candidate_worker_branch_count"] == 0
    assert result["pending_worker_pr_count"] == 1
    assert result["pending_worker_prs"][0]["pr_number"] == 42


def test_pending_worker_review_filter_preserves_ready_or_orphan_branches():
    refs = [
        {"branch": "worker/wait"},
        {"branch": "worker/green"},
        {"branch": "worker/orphan"},
    ]
    prs = [
        {"number": 41, "updated_at": "2099-01-01T00:00:00Z",
         "head": {"ref": "worker/wait", "sha": "a1"}},
        {"number": 42, "head": {"ref": "worker/green", "sha": "b2"}},
    ]
    with mock.patch.object(select_role, "list_open_prs", return_value=prs):
        with mock.patch.object(
            select_role, "commit_combined_state",
            side_effect=lambda _repo, sha, _token: (
                "pending" if sha == "a1" else "success"
            ),
        ):
            actionable, waiting = select_role.split_pending_worker_reviews(
                refs, "silasfelinus/conductor", "fake-token"
            )
    assert [b["branch"] for b in actionable] == [
        "worker/green", "worker/orphan"
    ]
    assert waiting[0]["pr_number"] == 41
    assert waiting[0]["ci_state"] == "pending"


def test_long_pending_worker_pr_returns_to_reviewer():
    """conductor/t-220: zero check runs also reads as 'pending'; don't hide it forever."""
    from datetime import datetime, timezone

    now = datetime(2026, 11, 20, 14, 0, tzinfo=timezone.utc)
    refs = [{"branch": "worker/fresh"}, {"branch": "worker/stuck"}, {"branch": "worker/nodate"}]
    prs = [
        {"number": 61, "updated_at": "2026-11-20T13:30:00Z",
         "head": {"ref": "worker/fresh", "sha": "f1"}},
        {"number": 62, "updated_at": "2026-11-20T12:00:00Z",
         "head": {"ref": "worker/stuck", "sha": "s1"}},
        {"number": 63, "head": {"ref": "worker/nodate", "sha": "n1"}},
    ]
    with mock.patch.object(select_role, "list_open_prs", return_value=prs), \
            mock.patch.object(select_role, "commit_combined_state", return_value="pending"):
        actionable, waiting = select_role.split_pending_worker_reviews(
            refs, "silasfelinus/conductor", "fake-token", now=now
        )
    assert [b["branch"] for b in actionable] == ["worker/stuck", "worker/nodate"]
    assert [w["pr_number"] for w in waiting] == [61]


def test_worker_review_filter_fails_safe_on_unknown_ci():
    refs = [{"branch": "worker/unknown"}]
    prs = [{"number": 51, "head": {"ref": "worker/unknown", "sha": "a1"}}]
    with mock.patch.object(select_role, "list_open_prs", return_value=prs):
        with mock.patch.object(
            select_role, "commit_combined_state", return_value=None
        ):
            actionable, waiting = select_role.split_pending_worker_reviews(
                refs, "silasfelinus/conductor", "fake-token"
            )
    assert actionable == refs
    assert waiting == []


def test_reviewer_outranks_everything():
    with _apply(_patched(
        remote_worker_branches=[{"branch": "worker/x-t-001"}],
        failing_scheduled_workflows=[{"repo": "silasfelinus/conductor", "workflow": "process-task-events.yml"}],
        red_stale_prs=[{"repo": "silasfelinus/conductor", "number": 1}],
        stranded_branches=[{"repo": "silasfelinus/kind_robots", "branch": "claude/some-stale"}],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role()

    assert result["role"] == "reviewer"
    assert result["candidate_worker_branch_count"] == 1
    # Other signals still surfaced even though they didn't win the role, so a
    # session that clears the reviewer queue doesn't have to re-scan from
    # scratch for what's next.
    assert result["failing_scheduled_workflow_count"] == 1
    assert result["red_stale_pr_count"] == 1
    assert result["stranded_branch_count"] == 1
    assert result["site_audit_overdue"] is True
    assert result["ready_task"]["task_id"] == "t-002"


def test_reviewer_triggered_by_green_reviewable_pr_alone():
    """No worker/* branch at all -- a lone green, grace-period-cleared
    claude/* PR must still win the reviewer role (conductor/t-083)."""
    with _apply(_patched(
        reviewable_claude_prs=[{"repo": "silasfelinus/conductor", "number": 5, "branch": "claude/x"}],
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role()

    assert result["role"] == "reviewer"
    assert result["candidate_reviewable_pr_count"] == 1
    assert "green non-worker/* PR" in result["reason"]


def test_reviewer_reason_mentions_both_signals_when_both_present():
    with _apply(_patched(
        remote_worker_branches=[{"branch": "worker/x-t-001"}],
        reviewable_claude_prs=[{"repo": "silasfelinus/conductor", "number": 5, "branch": "claude/x"}],
    )):
        result = select_role.select_role()

    assert result["role"] == "reviewer"
    assert "open worker/* branch" in result["reason"]
    assert "green non-worker/* PR" in result["reason"]


def test_workflow_medic_outranks_pr_medic_branch_medic_audit_and_worker():
    with _apply(_patched(
        failing_scheduled_workflows=[
            {"repo": "silasfelinus/conductor", "workflow": "process-task-events.yml", "consecutive_failures": 4}
        ],
        red_stale_prs=[{"repo": "silasfelinus/kind_robots", "number": 42, "ci_state": "failure"}],
        stranded_branches=[{"repo": "silasfelinus/conductor", "branch": "claude/some-stale"}],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role()

    assert result["role"] == "workflow-medic"
    assert "process-task-events.yml" in result["reason"]
    # Other signals still surfaced even though they didn't win the role.
    assert result["red_stale_pr_count"] == 1
    assert result["stranded_branch_count"] == 1


def test_pr_medic_outranks_branch_medic_audit_and_worker():
    with _apply(_patched(
        red_stale_prs=[{"repo": "silasfelinus/kind_robots", "number": 42, "ci_state": "failure"}],
        stranded_branches=[{"repo": "silasfelinus/conductor", "branch": "claude/some-stale"}],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role()

    assert result["role"] == "pr-medic"
    assert "1 open PR" in result["reason"]
    assert "silasfelinus/kind_robots" in result["reason"]


def test_branch_medic_outranks_audit_and_worker():
    with _apply(_patched(
        stranded_branches=[{"repo": "silasfelinus/kind_robots", "branch": "claude/orphaned-work"}],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role()

    assert result["role"] == "branch-medic"
    assert result["stranded_branches"][0]["branch"] == "claude/orphaned-work"
    assert "silasfelinus/kind_robots" in result["reason"]


def test_daily_creative_outranks_site_audit_and_worker():
    with _apply(_patched(
        daily_commitments=[{
            "project": "animation-manager",
            "task_id": "t-007",
            "title": "Build a new screensaver",
            "last_checked": "2026-09-22",
            "last_completed": "2026-09-21",
        }],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "daily-creative"
    assert "animation-manager/t-007" in result["reason"]
    assert result["due_daily_commitment_count"] == 1
    assert result["site_audit_overdue"] is True
    assert result["ready_task"]["task_id"] == "t-002"


def test_branch_medic_outranks_daily_creative():
    with _apply(_patched(
        stranded_branches=[{"repo": "silasfelinus/kind_robots", "branch": "worker/orphan"}],
        daily_commitments=[{
            "project": "animation-manager",
            "task_id": "t-007",
            "title": "Build a new screensaver",
            "last_checked": "2026-09-22",
            "last_completed": "2026-09-21",
        }],
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "branch-medic"
    assert result["due_daily_commitment_count"] == 1


def test_daily_creative_downgrades_when_github_signals_are_unverified():
    with _apply(_patched(
        daily_commitments=[{
            "project": "animation-manager",
            "task_id": "t-007",
            "title": "Build a new screensaver",
            "last_checked": "2026-09-22",
            "last_completed": "2026-09-21",
        }],
    )):
        result = select_role.select_role(github_token="")

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "daily-creative"


def test_site_auditor_outranks_worker_when_overdue():
    with _apply(_patched(audit_status=AUDIT_OVERDUE, queue_summary=SOME_READY_TASK)):
        result = select_role.select_role()

    assert result["role"] == "site-auditor"
    assert "25 days" in result["reason"]
    assert "AUDIT-REPORT-2026-07-01.md" in result["reason"]
    # Ready task still surfaced even though it didn't win.
    assert result["ready_task"]["task_id"] == "t-002"


def test_site_auditor_reason_when_audit_has_never_run():
    with _apply(_patched(audit_status=AUDIT_NEVER_RUN)):
        result = select_role.select_role()

    assert result["role"] == "site-auditor"
    assert "never run" in result["reason"]
    assert result["site_audit_last_report"] is None


def test_worker_when_only_ready_task_exists_and_audit_not_due():
    # github_token set + no failures -> github_api_unreachable is False, so
    # the conductor/t-115 downgrade below never applies and this exercises
    # plain decision-order logic only.
    with _apply(_patched(queue_summary=SOME_READY_TASK)):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "worker"
    assert "some-project/t-002" in result["reason"]


def test_idle_when_nothing_needs_doing():
    with _apply(_patched()):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "idle"
    # Silas, 2026-09-29: idle is never a stopping point -- it hands the
    # session the fallback ladder to walk.
    assert result["idle_ladder"] == select_role.IDLE_LADDER
    assert "NOT a stop" in result["reason"]


def test_idle_ladder_empty_when_real_work_exists():
    with _apply(_patched(queue_summary=SOME_READY_TASK)):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "worker"
    assert result["idle_ladder"] == []


# --- stale-recurring: conductor/t-118 ---------------------------------------


def test_stale_recurring_outranked_by_worker_when_ready_task_exists():
    """A genuinely ready task always wins over a stale recurring task -- this
    role never preempts real new work, it only fires as a fallback."""
    with _apply(_patched(
        queue_summary=SOME_READY_TASK,
        stale_recurring_tasks=[{"project": "dream-cycle", "task_id": "t-006", "title": "x", "days_since": 10}],
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "worker"
    # Still surfaced even though it didn't win, same convention as every
    # other non-winning signal.
    assert result["stale_recurring_task_count"] == 1


def test_stale_recurring_wins_over_idle_when_no_ready_task():
    with _apply(_patched(
        stale_recurring_tasks=[
            {"project": "dream-cycle", "task_id": "t-006", "title": "Daily Dream maintenance", "days_since": 10}
        ],
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "stale-recurring"
    assert "dream-cycle/t-006" in result["reason"]


def test_stale_recurring_outranked_by_higher_signals():
    with _apply(_patched(
        remote_worker_branches=[{"branch": "worker/x-t-001"}],
        stale_recurring_tasks=[{"project": "dream-cycle", "task_id": "t-006", "title": "x", "days_since": 10}],
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "reviewer"
    assert result["stale_recurring_task_count"] == 1


def test_stale_recurring_downgrades_to_reviewer_uncertain_when_api_unreachable():
    with _apply(_patched(
        stale_recurring_tasks=[{"project": "dream-cycle", "task_id": "t-006", "title": "x", "days_since": 10}],
    )):
        result = select_role.select_role(github_token="")  # no token -> unreachable

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "stale-recurring"


def test_remote_refresh_failure_does_not_crash_selection():
    with mock.patch.object(
        select_role.run_reviewer, "refresh_remotes", side_effect=RuntimeError("network down")
    ), mock.patch.object(
        select_role.run_reviewer, "remote_worker_branches", return_value=[]
    ), mock.patch.object(
        select_role, "find_reviewable_claude_prs", return_value=[]
    ), mock.patch.object(
        select_role, "find_failing_scheduled_workflows", return_value=[]
    ), mock.patch.object(
        select_role, "find_red_stale_prs", return_value=[]
    ), mock.patch.object(
        select_role, "find_stranded_branches", return_value=[]
    ), mock.patch.object(
        select_role, "site_audit_status", return_value=AUDIT_NOT_OVERDUE
    ), mock.patch.object(
        select_role.run_worker, "build_queue_summary", return_value=EMPTY_QUEUE
    ), mock.patch.object(
        select_role.run_worker, "load_roadmaps", return_value=[]
    ), mock.patch.object(
        select_role, "find_due_daily_commitments", return_value=[]
    ), mock.patch.object(
        select_role, "find_stale_recurring_tasks", return_value=[]
    ), mock.patch.object(
        select_role, "find_gate_triage_findings", return_value=[]
    ), mock.patch.object(
        select_role, "semantic_intent_review_status", return_value={"due": False, "upcoming": False}
    ):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "idle"


def test_select_role_checks_both_default_repos():
    """select_role() should pass DEFAULT_REPOS through to both aggregators
    when the caller doesn't override `repos=`."""
    with mock.patch.object(select_role.run_reviewer, "refresh_remotes"), mock.patch.object(
        select_role.run_reviewer, "remote_worker_branches", return_value=[]
    ), mock.patch.object(
        select_role, "find_reviewable_claude_prs", return_value=[]
    ), mock.patch.object(
        select_role, "find_failing_scheduled_workflows", return_value=[]
    ), mock.patch.object(
        select_role, "find_red_stale_prs", return_value=[]
    ) as find_red, mock.patch.object(
        select_role, "find_stranded_branches", return_value=[]
    ) as find_stranded, mock.patch.object(
        select_role, "site_audit_status", return_value=AUDIT_NOT_OVERDUE
    ), mock.patch.object(
        select_role.run_worker, "build_queue_summary", return_value=EMPTY_QUEUE
    ), mock.patch.object(
        select_role.run_worker, "load_roadmaps", return_value=[]
    ), mock.patch.object(
        select_role, "find_due_daily_commitments", return_value=[]
    ), mock.patch.object(
        select_role, "find_stale_recurring_tasks", return_value=[]
    ):
        select_role.select_role()

    assert find_red.call_args.args[0] == list(select_role.DEFAULT_REPOS)
    assert find_stranded.call_args.args[0] == list(select_role.DEFAULT_REPOS)


# --- github_api_unreachable: conductor/t-084 --------------------------------


def test_github_api_unreachable_when_token_missing():
    """No GITHUB_TOKEN -> every GitHub-backed signal short-circuits to empty
    without ever attempting a call. That's still "never actually checked",
    not "checked and found nothing", so the flag must be set."""
    with _apply(_patched()):
        result = select_role.select_role(github_token='')

    assert result["github_api_unreachable"] is True
    assert "no GITHUB_TOKEN" in result["github_api_unreachable_detail"]


def test_github_api_reachable_and_flag_false_when_token_present_and_no_failures():
    with _apply(_patched()):
        result = select_role.select_role(github_token='fake-token')

    assert result["github_api_unreachable"] is False
    assert result["github_api_unreachable_detail"] is None


def test_github_api_unreachable_surfaced_when_real_requests_fail():
    """A 403/network failure against api.github.com must flip the flag even
    though every affected signal still degrades cleanly to an empty list
    (conductor/t-084's whole point: that emptiness alone is indistinguishable
    from a genuine zero-signal result unless this flag is checked). Per
    conductor/t-115, the resulting role is also downgraded from the bare
    "idle" it would otherwise be to "reviewer-uncertain" — see the dedicated
    tests below."""
    with mock.patch.object(select_role.run_reviewer, "refresh_remotes"), mock.patch.object(
        select_role.run_reviewer, "remote_worker_branches", return_value=[]
    ), mock.patch.object(
        select_role.branch_janitor, "list_remote_branches", return_value=[]
    ), mock.patch.object(
        select_role, "site_audit_status", return_value=AUDIT_NOT_OVERDUE
    ), mock.patch.object(
        select_role.run_worker, "build_queue_summary", return_value=EMPTY_QUEUE
    ), mock.patch.object(
        select_role.run_worker, "load_roadmaps", return_value=[]
    ), mock.patch.object(
        select_role, "find_due_daily_commitments", return_value=[]
    ), mock.patch.object(
        select_role, "find_stale_recurring_tasks", return_value=[]
    ), mock.patch.object(
        select_role, "find_gate_triage_findings", return_value=[]
    ), mock.patch.object(
        select_role, "semantic_intent_review_status", return_value={"due": False, "upcoming": False}
    ), mock.patch(
        "urllib.request.urlopen",
        side_effect=urllib.error.HTTPError("url", 403, "Forbidden", {}, None),
    ):
        result = select_role.select_role(github_token='fake-token')

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "idle"
    assert result["candidate_reviewable_pr_count"] == 0
    assert result["github_api_unreachable"] is True


# --- reviewer-uncertain downgrade: conductor/t-115 --------------------------


def test_worker_downgrades_to_reviewer_uncertain_when_api_unreachable():
    """The exact miss this task documents (root TALKBACK.md, 2026-08-13 ~05:15
    UTC): a ready task exists, but github_api_unreachable is true, so the
    reviewer/pr-medic/etc. checks it beat never got real signal. `worker`
    alone would silently hide that from a caller reading only `role`."""
    with _apply(_patched(queue_summary=SOME_READY_TASK)):
        result = select_role.select_role(github_token='')  # no token -> unreachable

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "worker"
    assert "some-project/t-002" in result["underlying_reason"]
    assert "GitHub API was unreachable" in result["reason"]
    assert "worker" in result["reason"]


def test_idle_downgrades_to_reviewer_uncertain_when_api_unreachable():
    with _apply(_patched()):
        result = select_role.select_role(github_token='')

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "idle"


def test_worker_not_downgraded_when_api_reachable():
    """The downgrade is conditional on github_api_unreachable, not automatic
    for worker/idle — a fully-reachable API with genuinely nothing to review
    must still recommend a bare `worker`."""
    with _apply(_patched(queue_summary=SOME_READY_TASK)):
        result = select_role.select_role(github_token='fake-token')

    assert result["role"] == "worker"
    assert result["underlying_role"] == "worker"


def test_reviewer_role_not_downgraded_even_when_api_unreachable():
    """Roles that already required a real GitHub-backed finding to win
    (reviewer, workflow-medic, pr-medic, branch-medic, site-auditor) are
    trustworthy regardless of github_api_unreachable — only worker/idle ever
    get downgraded."""
    with _apply(_patched(remote_worker_branches=["worker/some-task"])):
        result = select_role.select_role(github_token='')

    assert result["role"] == "reviewer"
    assert result["underlying_role"] == "reviewer"
    assert result["github_api_unreachable"] is True


def test_gh_request_records_failure_for_reachability_tracking():
    select_role._reset_github_reachability_tracking()
    with mock.patch(
        "urllib.request.urlopen",
        side_effect=urllib.error.HTTPError("url", 403, "Forbidden", {}, None),
    ):
        result = select_role._gh_request("https://api.github.com/repos/x/y/pulls", "token")

    assert result is None
    assert select_role._unreachable_urls == ["https://api.github.com/repos/x/y/pulls"]
    select_role._reset_github_reachability_tracking()  # leave tracker clean for other tests


def test_select_role_resets_tracker_between_calls():
    """A stale failure from a prior call must never leak into a later,
    fully-successful call's result."""
    select_role._unreachable_urls.append("https://stale-from-a-previous-run")
    with _apply(_patched()):
        result = select_role.select_role(github_token='fake-token')

    assert result["github_api_unreachable"] is False


# --- find_red_stale_prs: aggregates across repos ---------------------------


def _fake_gh_request(routes):
    """routes: {url_substring: parsed_json}. Falls back to None (simulating
    an unreachable/errored call) for anything unmatched."""

    def _request(url, token):
        for substring, value in routes.items():
            if substring in url:
                return value
        return None

    return _request


# --- commit_combined_state: check-runs based combined CI state (conductor/t-154) --


def test_commit_combined_state_success_when_every_run_completed_clean():
    routes = {
        "/commits/sha1/check-runs": {
            "check_runs": [
                {"status": "completed", "conclusion": "success"},
                {"status": "completed", "conclusion": "skipped"},
                {"status": "completed", "conclusion": "neutral"},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha1", "tok") == "success"


def test_commit_combined_state_pending_when_any_run_incomplete():
    routes = {
        "/commits/sha2/check-runs": {
            "check_runs": [
                {"status": "completed", "conclusion": "success"},
                {"status": "in_progress", "conclusion": None},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha2", "tok") == "pending"


def test_commit_combined_state_pending_when_no_check_runs_at_all():
    routes = {"/commits/sha3/check-runs": {"check_runs": []}}
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha3", "tok") == "pending"


def test_commit_combined_state_failure_on_bad_conclusion():
    routes = {
        "/commits/sha4/check-runs": {
            "check_runs": [
                {"status": "completed", "conclusion": "success"},
                {"status": "completed", "conclusion": "failure"},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha4", "tok") == "failure"


def test_commit_combined_state_ignores_superseded_failed_attempt():
    routes = {
        "/commits/sha-rerun/check-runs": {
            "check_runs": [
                {
                    "id": 100,
                    "name": "Worker PR handoff template",
                    "app": {"slug": "github-actions"},
                    "status": "completed",
                    "conclusion": "failure",
                },
                {
                    "id": 101,
                    "name": "Worker PR handoff template",
                    "app": {"slug": "github-actions"},
                    "status": "completed",
                    "conclusion": "success",
                },
                {
                    "id": 200,
                    "name": "Security Audit",
                    "app": {"slug": "github-actions"},
                    "status": "completed",
                    "conclusion": "success",
                },
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha-rerun", "tok") == "success"


def test_commit_combined_state_latest_failed_attempt_still_fails():
    routes = {
        "/commits/sha-rerun-red/check-runs": {
            "check_runs": [
                {
                    "id": 100,
                    "name": "TypeScript Type Check",
                    "app": {"slug": "github-actions"},
                    "status": "completed",
                    "conclusion": "success",
                },
                {
                    "id": 101,
                    "name": "TypeScript Type Check",
                    "app": {"slug": "github-actions"},
                    "status": "completed",
                    "conclusion": "failure",
                },
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha-rerun-red", "tok") == "failure"


def test_commit_combined_state_returns_none_on_request_failure():
    with mock.patch.object(select_role, "_gh_request", return_value=None):
        assert select_role.commit_combined_state("silasfelinus/conductor", "sha5", "tok") is None


def test_commit_combined_state_paginates_check_runs():
    page1 = {"check_runs": [{"status": "completed", "conclusion": "success"}] * 100}
    page2 = {"check_runs": [{"status": "completed", "conclusion": "failure"}]}
    calls: list[str] = []

    def fake_request(url, token):
        calls.append(url)
        # Note: "per_page=100" itself contains "page=1" as a substring, so
        # matching must anchor on "&page=" (the pagination param), not just
        # "page=1" / "page=2" bare.
        if "&page=1" in url:
            return page1
        if "&page=2" in url:
            return page2
        return {"check_runs": []}

    with mock.patch.object(select_role, "_gh_request", side_effect=fake_request):
        state = select_role.commit_combined_state("silasfelinus/conductor", "sha6", "tok")

    assert state == "failure"  # the 101st run, on page 2, is the deciding one
    assert len(calls) == 2


def test_find_red_stale_prs_flags_failing_and_old_enough():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {
        "number": 7,
        "title": "broken thing",
        "html_url": "https://github.com/x/y/pull/7",
        "head": {"sha": "deadbeef"},
        "updated_at": "2026-07-26T05:00:00Z",  # 7 hours old
    }
    routes = {
        "/pulls?state=open": [pr],
        "/commits/deadbeef/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "failure"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_red_stale_prs_in_repo(
            "silasfelinus/conductor", "fake-token", stale_hours=3.0, now=now
        )

    assert len(flagged) == 1
    assert flagged[0]["number"] == 7
    assert flagged[0]["ci_state"] == "failure"


def test_find_red_stale_prs_ignores_fresh_failures_still_being_iterated():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {"number": 8, "head": {"sha": "cafef00d"}, "updated_at": "2026-07-26T11:00:00Z"}  # 1 hour old
    routes = {
        "/pulls?state=open": [pr],
        "/commits/cafef00d/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "failure"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_red_stale_prs_in_repo(
            "silasfelinus/conductor", "fake-token", stale_hours=3.0, now=now
        )

    assert flagged == []  # red, but still actively being iterated on


def test_find_red_stale_prs_ignores_passing_ci():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {"number": 9, "head": {"sha": "abc123"}, "updated_at": "2026-07-26T05:00:00Z"}
    routes = {
        "/pulls?state=open": [pr],
        "/commits/abc123/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "success"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_red_stale_prs_in_repo(
            "silasfelinus/conductor", "fake-token", stale_hours=3.0, now=now
        )

    assert flagged == []


def test_find_red_stale_prs_returns_empty_without_a_token():
    """No GITHUB_TOKEN -> skip cleanly, never attempt an unauthenticated call."""
    with mock.patch.object(select_role, "list_open_prs") as list_open_prs:
        flagged = select_role.find_red_stale_prs_in_repo("silasfelinus/conductor", "", stale_hours=3.0)

    list_open_prs.assert_not_called()
    assert flagged == []


def test_find_red_stale_prs_aggregates_across_repos():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    conductor_pr = {"number": 1, "head": {"sha": "aaa"}, "updated_at": "2026-07-26T05:00:00Z"}
    kr_pr = {"number": 2, "head": {"sha": "bbb"}, "updated_at": "2026-07-26T05:00:00Z"}

    def fake_in_repo(repo, token, *, stale_hours, now=None):
        return [{"repo": repo, "number": (conductor_pr if repo.endswith("conductor") else kr_pr)["number"]}]

    with mock.patch.object(select_role, "find_red_stale_prs_in_repo", side_effect=fake_in_repo):
        flagged = select_role.find_red_stale_prs(
            ["silasfelinus/conductor", "silasfelinus/kind_robots"], "fake-token", stale_hours=3.0, now=now
        )

    assert {f["repo"] for f in flagged} == {"silasfelinus/conductor", "silasfelinus/kind_robots"}
    assert len(flagged) == 2


# --- find_failing_scheduled_workflows: a scheduled workflow failing run after run --


def test_consecutive_failing_runs_counts_from_newest_until_a_success():
    runs = [
        {"status": "completed", "conclusion": "failure"},
        {"status": "completed", "conclusion": "failure"},
        {"status": "completed", "conclusion": "failure"},
        {"status": "completed", "conclusion": "success"},  # streak stops here
        {"status": "completed", "conclusion": "failure"},
    ]
    assert select_role.consecutive_failing_runs(runs) == 3


def test_consecutive_failing_runs_skips_in_progress_runs_without_breaking_streak():
    runs = [
        {"status": "in_progress", "conclusion": None},
        {"status": "completed", "conclusion": "failure"},
        {"status": "queued", "conclusion": None},
        {"status": "completed", "conclusion": "failure"},
    ]
    assert select_role.consecutive_failing_runs(runs) == 2


def test_consecutive_failing_runs_skips_cancelled_runs():
    runs = [
        {'status': 'completed', 'conclusion': 'cancelled'},
        {'status': 'completed', 'conclusion': 'failure'},
        {'status': 'completed', 'conclusion': 'cancelled'},
        {'status': 'completed', 'conclusion': 'success'},
    ]
    assert select_role.consecutive_failing_runs(runs) == 1
    assert select_role.consecutive_failing_runs(runs[:1] * 10) == 0


def test_consecutive_failing_runs_zero_when_latest_completed_run_succeeded():
    runs = [{"status": "completed", "conclusion": "success"}]
    assert select_role.consecutive_failing_runs(runs) == 0


def test_consecutive_failing_runs_empty_list():
    assert select_role.consecutive_failing_runs([]) == 0


def test_find_failing_scheduled_workflows_flags_at_or_above_threshold():
    routes = {
        "/actions/workflows/process-task-events.yml/runs": {
            "workflow_runs": [
                {"status": "completed", "conclusion": "failure", "html_url": "https://x/run/3"},
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "success"},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_failing_scheduled_workflows(
            "silasfelinus/conductor", "fake-token", fail_threshold=3
        )

    assert len(flagged) == 1
    assert flagged[0]["workflow"] == "process-task-events.yml"
    assert flagged[0]["consecutive_failures"] == 3
    assert flagged[0]["last_run_url"] == "https://x/run/3"


def test_find_failing_scheduled_workflows_ignores_streak_below_threshold():
    routes = {
        "/actions/workflows/process-task-events.yml/runs": {
            "workflow_runs": [
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "success"},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_failing_scheduled_workflows(
            "silasfelinus/conductor", "fake-token", fail_threshold=3
        )

    assert flagged == []


def test_find_failing_scheduled_workflows_checks_every_watched_workflow():
    routes = {
        "/actions/workflows/process-task-events.yml/runs": {
            "workflow_runs": [{"status": "completed", "conclusion": "failure"}] * 3
        },
        "/actions/workflows/other.yml/runs": {
            "workflow_runs": [{"status": "completed", "conclusion": "success"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_failing_scheduled_workflows(
            "silasfelinus/conductor",
            "fake-token",
            workflow_files=("process-task-events.yml", "other.yml"),
            fail_threshold=3,
        )

    assert {f["workflow"] for f in flagged} == {"process-task-events.yml"}


def test_find_failing_scheduled_workflows_returns_empty_without_a_token():
    with mock.patch.object(select_role, "workflow_runs_api") as workflow_runs_api:
        flagged = select_role.find_failing_scheduled_workflows("silasfelinus/conductor", "")

    workflow_runs_api.assert_not_called()
    assert flagged == []


def test_find_failing_scheduled_workflows_applies_per_workflow_threshold_override():
    # conductor/t-104: daily-digest.yml gets a lower bar than the flat
    # default since it only runs ~once/day -- 2 misses in a row should flag
    # it even though the flat default (3) would not yet.
    routes = {
        "/actions/workflows/daily-digest.yml/runs": {
            "workflow_runs": [
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "success"},
            ]
        },
        "/actions/workflows/hourly-conductor.yml/runs": {
            "workflow_runs": [
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "failure"},
                {"status": "completed", "conclusion": "success"},
            ]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_failing_scheduled_workflows(
            "silasfelinus/conductor",
            "fake-token",
            workflow_files=("daily-digest.yml", "hourly-conductor.yml"),
            fail_threshold=3,
            fail_thresholds={"daily-digest.yml": 2},
        )

    assert {f["workflow"] for f in flagged} == {"daily-digest.yml"}
    assert flagged[0]["fail_threshold"] == 2
    assert flagged[0]["consecutive_failures"] == 2


def test_default_watched_workflows_excludes_noisy_or_ambiguous_workflows():
    # These are deliberately left out (see DEFAULT_WATCHED_WORKFLOWS's own
    # comment) -- guard against silently re-adding them without the same
    # care that excluded them.
    assert "auto-art-generate.yml" not in select_role.DEFAULT_WATCHED_WORKFLOWS
    assert "security-audit.yml" not in select_role.DEFAULT_WATCHED_WORKFLOWS
    assert "roadmap-audit.yml" not in select_role.DEFAULT_WATCHED_WORKFLOWS
    assert "daily-digest-retry.yml" not in select_role.DEFAULT_WATCHED_WORKFLOWS
    # And the ones added deliberately are actually present.
    for name in (
        "process-task-events.yml",
        "hourly-conductor.yml",
        "branch-janitor.yml",
        "ci-janitor.yml",
        "process-color-art-events.yml",
        "daily-digest.yml",
        "monster-recast-art-jobs.yml",
    ):
        assert name in select_role.DEFAULT_WATCHED_WORKFLOWS
    assert select_role.DEFAULT_WORKFLOW_FAIL_THRESHOLDS == {"daily-digest.yml": 2}


def test_workflow_runs_api_returns_empty_on_unexpected_shape():
    with mock.patch.object(select_role, "_gh_request", return_value=None):
        assert select_role.workflow_runs_api("silasfelinus/conductor", "process-task-events.yml", "tok") == []


# --- find_reviewable_claude_prs: green, open, non-worker/* PRs (conductor/t-083) --


def test_find_reviewable_claude_prs_flags_green_pr_past_grace_period():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {
        "number": 5,
        "title": "bookkeeping-only fix",
        "html_url": "https://github.com/x/y/pull/5",
        "head": {"sha": "feedface", "ref": "claude/loving-wright-wnugs2"},
        "updated_at": "2026-07-26T11:30:00Z",  # 30 minutes old
    }
    routes = {
        "/pulls?state=open": [pr],
        "/commits/feedface/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "success"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_reviewable_claude_prs(
            "silasfelinus/conductor", "fake-token", grace_minutes=5.0, now=now
        )

    assert len(flagged) == 1
    assert flagged[0]["number"] == 5
    assert flagged[0]["branch"] == "claude/loving-wright-wnugs2"
    assert flagged[0]["ci_state"] == "success"


def test_find_reviewable_claude_prs_ignores_worker_branches():
    """worker/* branches are already covered by run_reviewer.remote_worker_branches()'s
    fast local-git check -- this function must not double-count them."""
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {
        "number": 6,
        "head": {"sha": "abc111", "ref": "worker/some-project-t-001"},
        "updated_at": "2026-07-26T11:00:00Z",
    }
    routes = {
        "/pulls?state=open": [pr],
        "/commits/abc111/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "success"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_reviewable_claude_prs(
            "silasfelinus/conductor", "fake-token", grace_minutes=5.0, now=now
        )

    assert flagged == []


def test_find_reviewable_claude_prs_ignores_non_green_ci():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {
        "number": 7,
        "head": {"sha": "bbb222", "ref": "claude/some-branch"},
        "updated_at": "2026-07-26T11:00:00Z",
    }
    routes = {
        "/pulls?state=open": [pr],
        "/commits/bbb222/check-runs": {
            "check_runs": [{"status": "in_progress", "conclusion": None}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_reviewable_claude_prs(
            "silasfelinus/conductor", "fake-token", grace_minutes=5.0, now=now
        )

    assert flagged == []


def test_find_reviewable_claude_prs_ignores_fresh_pr_still_pushing():
    """A PR updated moments ago may still be having its author actively push
    to it -- must not be flagged until it clears the grace period."""
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    pr = {
        "number": 8,
        "head": {"sha": "ccc333", "ref": "claude/some-branch"},
        "updated_at": "2026-07-26T11:58:00Z",  # 2 minutes old
    }
    routes = {
        "/pulls?state=open": [pr],
        "/commits/ccc333/check-runs": {
            "check_runs": [{"status": "completed", "conclusion": "success"}]
        },
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        flagged = select_role.find_reviewable_claude_prs(
            "silasfelinus/conductor", "fake-token", grace_minutes=5.0, now=now
        )

    assert flagged == []


def test_find_reviewable_claude_prs_returns_empty_without_a_token():
    with mock.patch.object(select_role, "list_open_prs") as list_open_prs:
        flagged = select_role.find_reviewable_claude_prs("silasfelinus/conductor", "", grace_minutes=5.0)

    list_open_prs.assert_not_called()
    assert flagged == []


def test_gh_request_degrades_on_unreachable_api_instead_of_crashing():
    """Matches ci_janitor.py/check_pr_merged_drift.py's convention: a 403/
    network failure against api.github.com (this sandbox's own known
    limitation) must never raise out of a role-selection call."""
    with mock.patch(
        "urllib.request.urlopen", side_effect=urllib.error.HTTPError("url", 403, "Forbidden", {}, None)
    ):
        result = select_role._gh_request("https://api.github.com/repos/x/y/pulls", "token")

    assert result is None


# --- find_stranded_branches: local (conductor) vs API (kind_robots) --------


def test_find_stranded_branches_local_delegates_to_branch_janitor_classify():
    with mock.patch.object(
        select_role.branch_janitor, "list_remote_branches", return_value=["claude/old-one"]
    ), mock.patch.object(
        select_role.branch_janitor, "is_merged", return_value=False
    ), mock.patch.object(
        select_role.branch_janitor, "branch_age_hours", return_value=999.0
    ):
        stranded = select_role.find_stranded_branches_local(stale_hours=12.0)

    assert stranded == ["claude/old-one"]


def test_find_stranded_branches_local_excludes_merged_and_fresh():
    with mock.patch.object(
        select_role.branch_janitor,
        "list_remote_branches",
        return_value=["claude/merged-one", "claude/fresh-one"],
    ), mock.patch.object(
        select_role.branch_janitor, "is_merged", side_effect=lambda b: b == "claude/merged-one"
    ), mock.patch.object(
        select_role.branch_janitor, "branch_age_hours", return_value=1.0
    ):
        stranded = select_role.find_stranded_branches_local(stale_hours=12.0)

    assert stranded == []


def test_find_stranded_branches_remote_flags_unmerged_and_old():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    routes = {
        "/branches?per_page=100": [{"name": "claude/keen-fermat-87rn74", "commit": {"sha": "abc"}}],
        "/compare/main...claude%2Fkeen-fermat-87rn74": {"status": "diverged"},
        "/commits/abc": {"commit": {"committer": {"date": "2026-07-21T22:00:00Z"}}},  # ~4 days old
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        stranded = select_role.find_stranded_branches_remote(
            "silasfelinus/kind_robots", "fake-token", stale_hours=12.0, now=now
        )

    assert len(stranded) == 1
    assert stranded[0]["branch"] == "claude/keen-fermat-87rn74"
    assert stranded[0]["repo"] == "silasfelinus/kind_robots"


def test_find_stranded_branches_remote_skips_branches_with_an_open_pr():
    """A branch already under an open PR (e.g. parked at a billing gate) is in
    review, not stranded -- branch-medic must not keep re-flagging it."""
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    routes = {
        "/pulls?state=open&per_page=100": [{"head": {"ref": "worker/gated-pr"}}],
        "/branches?per_page=100": [{"name": "worker/gated-pr", "commit": {"sha": "abc"}}],
        "/compare/main...worker%2Fgated-pr": {"status": "diverged"},
        "/commits/abc": {"commit": {"committer": {"date": "2026-07-21T22:00:00Z"}}},
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        stranded = select_role.find_stranded_branches_remote(
            "silasfelinus/kind_robots", "fake-token", stale_hours=12.0, now=now
        )

    assert stranded == []


def test_find_stranded_branches_remote_excludes_merged():
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    routes = {
        "/branches?per_page=100": [{"name": "claude/already-merged", "commit": {"sha": "def"}}],
        "/compare/main...claude%2Falready-merged": {"status": "identical"},
        "/commits/def": {"commit": {"committer": {"date": "2026-07-21T22:00:00Z"}}},
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        stranded = select_role.find_stranded_branches_remote(
            "silasfelinus/kind_robots", "fake-token", stale_hours=12.0, now=now
        )

    assert stranded == []


def test_find_stranded_branches_remote_never_flags_undetermined_merge_state():
    """A failed/ambiguous compare call must never be treated as "assume
    stranded" -- that would risk flagging real merged work as needing a
    branch-medic look."""
    now = datetime(2026, 7, 26, 12, 0, 0, tzinfo=timezone.utc)
    routes = {
        "/branches?per_page=100": [{"name": "claude/unknown-state", "commit": {"sha": "ghi"}}],
        # no /compare/ route -> _gh_request returns None -> status undetermined
        "/commits/ghi": {"commit": {"committer": {"date": "2026-07-21T22:00:00Z"}}},
    }
    with mock.patch.object(select_role, "_gh_request", side_effect=_fake_gh_request(routes)):
        stranded = select_role.find_stranded_branches_remote(
            "silasfelinus/kind_robots", "fake-token", stale_hours=12.0, now=now
        )

    assert stranded == []


def test_find_stranded_branches_remote_returns_empty_without_a_token():
    with mock.patch.object(select_role, "list_branches_api") as list_branches_api:
        stranded = select_role.find_stranded_branches_remote("silasfelinus/kind_robots", "", stale_hours=12.0)

    list_branches_api.assert_not_called()
    assert stranded == []


def test_find_stranded_branches_routes_local_repo_to_local_and_others_to_remote():
    with mock.patch.object(
        select_role, "find_stranded_branches_local", return_value=["claude/conductor-stale"]
    ) as local_fn, mock.patch.object(
        select_role,
        "find_stranded_branches_remote",
        return_value=[{"repo": "silasfelinus/kind_robots", "branch": "claude/kr-stale", "stale_hours": 20.0}],
    ) as remote_fn:
        stranded = select_role.find_stranded_branches(
            ["silasfelinus/conductor", "silasfelinus/kind_robots"], "fake-token", stale_hours=12.0
        )

    local_fn.assert_called_once()
    remote_fn.assert_called_once()
    assert remote_fn.call_args.args[0] == "silasfelinus/kind_robots"
    repos_seen = {b["repo"] for b in stranded}
    assert repos_seen == {"silasfelinus/conductor", "silasfelinus/kind_robots"}


# --- daily creative commitments: animation-manager/t-020 -----------------


def test_find_due_daily_commitments_flags_unchecked_pacific_day():
    roadmaps = [
        _recurring_roadmap("animation-manager", [{
            "id": "t-007",
            "title": "Build a new screensaver",
            "recurring": True,
            "daily_commitment": True,
            "status": "ready",
            "daily_last_checked": "2026-09-22",
            "daily_last_completed": "2026-09-21",
        }])
    ]

    due = select_role.find_due_daily_commitments(
        roadmaps, today=date(2026, 9, 23)
    )

    assert due == [{
        "project": "animation-manager",
        "task_id": "t-007",
        "title": "Build a new screensaver",
        "last_checked": "2026-09-22",
        "last_completed": "2026-09-21",
    }]


def test_find_due_daily_commitments_ignores_task_checked_today():
    roadmaps = [
        _recurring_roadmap("animation-manager", [{
            "id": "t-007",
            "recurring": True,
            "daily_commitment": True,
            "status": "ready",
            "daily_last_checked": "2026-09-23",
            "daily_last_completed": "2026-09-21",
        }])
    ]

    assert select_role.find_due_daily_commitments(
        roadmaps, today=date(2026, 9, 23)
    ) == []


def test_find_due_daily_commitments_ignores_blocked_or_nonrecurring_tasks():
    roadmaps = [
        _recurring_roadmap("animation-manager", [
            {
                "id": "t-007",
                "recurring": True,
                "daily_commitment": True,
                "status": "claimed",
                "daily_last_checked": "2026-09-22",
            },
            {
                "id": "t-008",
                "recurring": False,
                "daily_commitment": True,
                "status": "ready",
                "daily_last_checked": "2026-09-22",
            },
        ])
    ]

    assert select_role.find_due_daily_commitments(
        roadmaps, today=date(2026, 9, 23)
    ) == []


# --- stale-recurring: last_recurring_activity / find_stale_recurring_tasks -


def test_last_recurring_activity_reads_the_latest_ran_marker():
    task = {
        "note": (
            "Daily loop.\n"
            "RAN 2026-07-19 (~19:46 UTC): did a thing.\n"
            "RAN 2026-07-27 (~19:20 UTC): did another thing.\n"
        ),
        "updated": "2026-07-20T07:17:00Z",  # deliberately older than the latest RAN marker
    }
    assert select_role.last_recurring_activity(task) == date(2026, 7, 27)


def test_last_recurring_activity_counts_no_op_markers_too():
    """A NO-OP cycle is still a real, checked cycle (e.g. 'daily cap already
    hit today') -- it must count as activity, not as a gap."""
    task = {"note": "RAN 2026-07-28 (~21:09 UTC): x.\nNO-OP 2026-07-28 (~23:12 UTC): already ran today."}
    assert select_role.last_recurring_activity(task) == date(2026, 7, 28)


def test_last_recurring_activity_falls_back_to_updated_when_no_marker():
    """model-builder/t-029's convention: no RAN/NO-OP marker at all, just a
    reliably-bumped `updated:` field."""
    task = {"note": "Recurring bug-hunt cycle, no dated markers.", "updated": "2026-08-01T01:37:00Z"}
    assert select_role.last_recurring_activity(task) == date(2026, 8, 1)


def test_last_recurring_activity_tolerates_stray_yaml_quoting():
    """A pre-existing quirk elsewhere in this repo's roadmaps round-trips
    `updated: '''2026-08-14T09:36:21Z'''` through PyYAML as the literal
    string "'2026-08-14T09:36:21Z'" (quotes included) -- must still parse."""
    task = {"note": "no markers here", "updated": "'2026-08-14T09:36:21Z'"}
    assert select_role.last_recurring_activity(task) == date(2026, 8, 14)


def test_last_recurring_activity_prefers_later_of_note_and_updated():
    """Whichever signal is fresher wins -- neither is trusted blindly over
    the other (t-118's own scope note: 'check both before picking one')."""
    task = {"note": "RAN 2026-07-01 (old cycle).", "updated": "2026-08-10T00:00:00Z"}
    assert select_role.last_recurring_activity(task) == date(2026, 8, 10)


def test_last_recurring_activity_none_when_no_signal_at_all():
    assert select_role.last_recurring_activity({}) is None


def _recurring_roadmap(project, tasks):
    return {"_project": project, "tasks": tasks}


def test_find_stale_recurring_tasks_flags_overdue_ready_task():
    roadmaps = [
        _recurring_roadmap("dream-cycle", [
            {
                "id": "t-006",
                "title": "Daily Dream maintenance",
                "recurring": True,
                "status": "ready",
                "note": "RAN 2026-08-09 (~x UTC): did the thing.",
            }
        ])
    ]
    stale = select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14))
    assert stale == [{
        "project": "dream-cycle",
        "task_id": "t-006",
        "title": "Daily Dream maintenance",
        "last_activity": "2026-08-09",
        "days_since": 5,
    }]


def test_find_stale_recurring_tasks_skips_resting_task():
    # Regression: run_worker stopped re-exporting task_is_resting (#7783) and
    # select_role crashed with AttributeError on any overdue recurring task.
    roadmaps = [
        _recurring_roadmap("dream-cycle", [
            {
                "id": "t-006",
                "title": "Daily Dream maintenance",
                "recurring": True,
                "status": "ready",
                "rest_until": "2999-01-01T00:00:00Z",
                "note": "RAN 2026-08-09 (~x UTC): did the thing.",
            }
        ])
    ]
    assert select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14)) == []


def test_find_stale_recurring_tasks_ignores_fresh_task():
    roadmaps = [
        _recurring_roadmap("dream-cycle", [
            {"id": "t-006", "recurring": True, "status": "ready", "note": "RAN 2026-08-13 (~x UTC): x."}
        ])
    ]
    stale = select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14))
    assert stale == []


def test_find_stale_recurring_tasks_ignores_non_recurring_tasks():
    roadmaps = [
        _recurring_roadmap("some-project", [
            {"id": "t-001", "status": "ready", "note": "RAN 2026-01-01 (~x UTC): x."}
        ])
    ]
    assert select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14)) == []


def test_find_stale_recurring_tasks_ignores_non_ready_statuses():
    """A recurring task blocked on a human gate, an open claim, or an
    in-review PR isn't unattended, actionable work -- surfacing it here would
    be misleading (see find_stale_recurring_tasks()'s own docstring)."""
    roadmaps = [
        _recurring_roadmap("coloring-book", [
            {"id": "t-022", "recurring": True, "status": "needs-human", "note": "RAN 2026-01-01."},
            {"id": "t-023", "recurring": True, "status": "waiting", "note": "RAN 2026-01-01."},
            {"id": "t-024", "recurring": True, "status": "claimed", "note": "RAN 2026-01-01."},
            {"id": "t-025", "recurring": True, "status": "review", "note": "RAN 2026-01-01."},
            {"id": "t-026", "recurring": True, "status": "done", "note": "RAN 2026-01-01."},
        ])
    ]
    assert select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14)) == []


def test_find_stale_recurring_tasks_treats_no_signal_as_maximally_stale():
    roadmaps = [
        _recurring_roadmap("some-project", [{"id": "t-001", "recurring": True, "status": "ready"}])
    ]
    stale = select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14))
    assert stale == [{
        "project": "some-project",
        "task_id": "t-001",
        "title": None,
        "last_activity": None,
        "days_since": None,
    }]


def test_find_stale_recurring_tasks_exactly_at_threshold_counts_as_stale():
    roadmaps = [
        _recurring_roadmap("dream-cycle", [
            {"id": "t-006", "recurring": True, "status": "ready", "note": "RAN 2026-08-11 (~x UTC): x."}
        ])
    ]
    stale = select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14))
    assert len(stale) == 1
    assert stale[0]["days_since"] == 3


def test_find_stale_recurring_tasks_aggregates_across_roadmaps():
    roadmaps = [
        _recurring_roadmap("proj-a", [{"id": "t-001", "recurring": True, "status": "ready"}]),
        _recurring_roadmap("proj-b", [{"id": "t-002", "recurring": True, "status": "ready"}]),
    ]
    stale = select_role.find_stale_recurring_tasks(roadmaps, stale_days=3.0, today=date(2026, 8, 14))
    assert {(s["project"], s["task_id"]) for s in stale} == {("proj-a", "t-001"), ("proj-b", "t-002")}


# --- site-auditor: find_last_audit_report / site_audit_status --------------


def _make_report(tmp_path, name):
    (tmp_path / name).write_text("# audit\n")


def test_find_last_audit_report_returns_none_when_dir_has_no_reports(tmp_path):
    assert select_role.find_last_audit_report(tmp_path) is None


def test_find_last_audit_report_returns_none_when_dir_missing(tmp_path):
    assert select_role.find_last_audit_report(tmp_path / "does-not-exist") is None


def test_find_last_audit_report_picks_the_newest_by_date_not_filename_sort(tmp_path):
    # Deliberately out of lexicographic order to prove it's a real date parse,
    # not a string sort (which would get 2026-07-9 vs 2026-07-10 wrong).
    _make_report(tmp_path, "AUDIT-REPORT-2026-07-09.md")
    _make_report(tmp_path, "AUDIT-REPORT-2026-07-10.md")
    _make_report(tmp_path, "AUDIT-REPORT-2026-06-30.md")
    _make_report(tmp_path, "not-an-audit-report.md")  # must be ignored

    result = select_role.find_last_audit_report(tmp_path)

    assert result == ("AUDIT-REPORT-2026-07-10.md", date(2026, 7, 10))


def test_site_audit_status_never_run(tmp_path):
    status = select_role.site_audit_status(reports_dir=tmp_path, stale_days=7.0, today=date(2026, 7, 26))
    assert status == {"overdue": True, "last_report": None, "days_since": None}


def test_site_audit_status_not_overdue(tmp_path):
    _make_report(tmp_path, "AUDIT-REPORT-2026-07-24.md")
    status = select_role.site_audit_status(reports_dir=tmp_path, stale_days=7.0, today=date(2026, 7, 26))
    assert status == {"overdue": False, "last_report": "AUDIT-REPORT-2026-07-24.md", "days_since": 2}


def test_site_audit_status_overdue_at_exactly_the_threshold(tmp_path):
    """>= stale_days counts as overdue, not strictly >, so a run scheduled
    for exactly one week later isn't treated as "still fine" for an extra
    cycle."""
    _make_report(tmp_path, "AUDIT-REPORT-2026-07-19.md")
    status = select_role.site_audit_status(reports_dir=tmp_path, stale_days=7.0, today=date(2026, 7, 26))
    assert status == {"overdue": True, "last_report": "AUDIT-REPORT-2026-07-19.md", "days_since": 7}


# --- read-only contract, same pin as run_worker.py/run_reviewer.py ---------


def test_script_is_read_only_like_its_sources():
    text = SELECT_ROLE.read_text()
    for forbidden in ("def claim_task", "def set_task_status", "def write_roadmap", "delete_branch(", "'w')"):
        assert forbidden not in text, f"{forbidden!r} would make this script no longer read-only"


# --- gate-triage (check_gate_legitimacy.py, 2026-09-30) ----------------------

GATE_FINDING = {
    "project": "rainbow-butterflies",
    "task_id": "t-014",
    "title": "Review launch evidence",
    "findings": [{"code": "SHOULD_BE_WAITING", "detail": "depends_on t-009 is not done"}],
}


def test_gate_triage_outranks_worker():
    with _apply(_patched(queue_summary=SOME_READY_TASK, gate_triage_findings=[GATE_FINDING])):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "gate-triage"
    assert "rainbow-butterflies/t-014" in result["reason"]
    assert result["gate_triage_finding_count"] == 1


def test_site_audit_outranks_gate_triage():
    with _apply(_patched(audit_status=AUDIT_OVERDUE, gate_triage_findings=[GATE_FINDING])):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "site-auditor"
    assert result["gate_triage_findings"] == [GATE_FINDING]


def test_gate_triage_downgrades_when_github_unreachable():
    with _apply(_patched(gate_triage_findings=[GATE_FINDING])):
        result = select_role.select_role()

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "gate-triage"


ART_FAILURE = {
    "source": "project-art",
    "target": "projects/images/x-icon.webp",
    "kind": "contract-rejected",
    "rules": ["text-exclusion-pile"],
    "first_seen": "2026-10-07",
}


def test_art_medic_outranks_branch_medic_daily_audit_and_worker():
    with _apply(_patched(
        art_queue_failures=[ART_FAILURE],
        stranded_branches=[{"repo": "silasfelinus/conductor", "branch": "claude/some-stale"}],
        daily_commitments=[{"project": "animation-manager", "task_id": "t-007"}],
        audit_status=AUDIT_OVERDUE,
        queue_summary=SOME_READY_TASK,
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "art-medic"
    assert result["playbook"] == "docs/agents/roles/art-medic.md"
    assert "1 contract-rejected" in result["reason"]
    assert result["art_queue_failure_count"] == 1
    assert result["stranded_branch_count"] == 1


def test_pr_medic_outranks_art_medic():
    with _apply(_patched(
        art_queue_failures=[ART_FAILURE],
        red_stale_prs=[{"repo": "silasfelinus/kind_robots", "number": 42, "ci_state": "failure"}],
    )):
        result = select_role.select_role(github_token="fake-token")

    assert result["role"] == "pr-medic"
    assert result["art_queue_failure_count"] == 1


def test_art_medic_downgrades_when_github_signals_are_unverified():
    with _apply(_patched(art_queue_failures=[ART_FAILURE])):
        result = select_role.select_role()

    assert result["role"] == "reviewer-uncertain"
    assert result["underlying_role"] == "art-medic"


def test_find_art_queue_failures_reads_the_health_file(tmp_path, monkeypatch):
    health = tmp_path / "health.yaml"
    health.write_text(select_role.art_queue_health.dump([ART_FAILURE, {
        "source": "requests", "target": "a.webp", "kind": "timeout", "first_seen": "2999-01-01",
    }]))
    monkeypatch.setattr(select_role.art_queue_health, "HEALTH_FILE", health)

    found = REAL_FIND_ART_QUEUE_FAILURES()

    # The rejection is always work; a fresh timeout is not yet.
    assert [f["target"] for f in found] == ["projects/images/x-icon.webp"]


def test_unreadable_art_queue_health_does_not_break_selection(tmp_path, monkeypatch):
    health = tmp_path / "health.yaml"
    health.write_text("failures: [unclosed\n")
    monkeypatch.setattr(select_role.art_queue_health, "HEALTH_FILE", health)

    assert REAL_FIND_ART_QUEUE_FAILURES() == []


def test_unrecorded_art_routes_to_art_medic():
    # Silas, 2026-11-11 PT: rendered-but-unrecorded art is a sweep the rotation owns.
    with _apply(_patched(queue_summary=SOME_READY_TASK)), mock.patch.object(
        select_role, "find_unrecorded_art_items",
        return_value=["triage 53 unrecorded render(s) in projects/monstress-convention/art/RECOVERED-2026-11-11.yaml"],
    ):
        result = select_role.select_role(github_token="fake-token")
    assert result["role"] == "art-medic"
    assert result["unrecorded_art"]
    assert "unrecorded-art" in result["reason"] and "RECOVERED" in result["reason"]
    assert result["playbook"] == "docs/agents/roles/art-medic.md"


def test_undelivered_art_choices_route_to_art_medic():
    # Silas, 2026-12-04 PT: "Yes on the conductor step that reads my choices".
    with _apply(_patched(queue_summary=SOME_READY_TASK)), mock.patch.object(
        select_role, "find_art_choice_items",
        return_value=["deliver 12 chosen render(s) for slime-city (9 swap, 3 deliver)"],
    ):
        result = select_role.select_role(github_token="fake-token")
    assert result["role"] == "art-medic"
    assert result["art_choices"]
    assert "art-choice" in result["reason"] and "slime-city" in result["reason"]
    assert result["playbook"] == "docs/agents/roles/art-medic.md"


def test_specialist_playbooks_preserve_dispatch_and_exception_priority():
    for hint in ("developer", "content", "art", "qa", "daily-creative"):
        queue = dict(SOME_READY_TASK, ready_task=dict(SOME_READY_TASK["ready_task"], role_hint=hint))
        with _apply(_patched(queue_summary=queue)):
            result = select_role.select_role(github_token="fake-token")
        assert result["role"] == "worker"
        assert result["playbook"] == f"docs/agents/roles/{hint}.md"
    assert select_role.assigned_playbook("daily-creative") == "docs/agents/roles/daily-creative.md"
    assert select_role.assigned_playbook("reviewer-uncertain", {"role_hint": "art"}) == "docs/agents/roles/reviewer.md"
    assert select_role.assigned_playbook("worker", {"role_hint": "unknown"}) == "docs/agents/roles/worker.md"


def test_pending_worker_pr_lookup_reports_skipped_without_token():
    """conductor/t-223: a zero pending count without a token means 'not checked'."""
    with _apply(_patched(remote_worker_branches=[{"branch": "worker/inflight"}])):
        result = select_role.select_role()
    assert result["pending_worker_pr_count"] == 0
    assert result["pending_worker_pr_lookup"] == select_role.PENDING_PR_LOOKUP_NO_TOKEN
    assert select_role.compact_result(result)["pending_worker_pr_lookup"] == "skipped-no-token"


def test_pending_worker_pr_lookup_reports_checked_with_token():
    with _apply(_patched(remote_worker_branches=[{"branch": "worker/inflight"}])):
        result = select_role.select_role(github_token="fake-token")
    assert result["pending_worker_pr_lookup"] == select_role.PENDING_PR_LOOKUP_CHECKED


def test_pending_worker_pr_lookup_state_shapes():
    branches = [{"branch": "worker/a"}]
    assert select_role.pending_worker_pr_lookup_state([], "", False) == "no-worker-branches"
    assert select_role.pending_worker_pr_lookup_state(branches, "", False) == "skipped-no-token"
    assert select_role.pending_worker_pr_lookup_state(branches, "t", True) == "skipped-api-error"
    assert select_role.pending_worker_pr_lookup_state(branches, "t", False) == "checked"
