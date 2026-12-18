#!/usr/bin/env python3
"""
select_role.py — decide the right role on arrival (conductor/t-026, extended).

Neither role is a property of which trigger fired a session; it's a property
of what the repo(s) actually need right now. This script is the single front
door a session runs FIRST, before following AGENTS.md's per-role steps — it
answers "what needs me today?" so a session that was scheduled as one role
but finds nothing for it does not idle or no-op: it picks up whatever real
work exists instead.

Root cause this replaces (conductor/t-026): platform triggers assign a role
BEFORE a session ever looks at live state, so a mismatched trigger schedule
produces no-ops (documented case: the Reviewer trigger fired 48+ times with
zero worker/* PRs to review). The trigger schedule itself is a platform-level
setting outside this repo — this script is the repo-side half of the fix.

Cross-repo (Silas, 2026-07-25/26, widened 2026-08-27): pr-medic and branch-medic
cover the actively maintained code repos by default: silasfelinus/conductor,
silasfelinus/kind_robots, silasfelinus/Kapowarr, and
silasfelinus/cthulhuquarium. The conductor repo (this script's own checkout)
uses fast local git commands (via branch_janitor.py, no API calls); the other
repos have no local checkout guaranteed to exist in every session/job that
runs this script, so they're checked via the GitHub REST API instead (list
branches, per-branch commit date, and the compare API to determine merge
state) — same information, different transport. `worker`/`reviewer` stay
conductor-only: `worker/*` branch naming and roadmap-tracked ready tasks are
conductor-repo concepts by this system's own architecture (target-repo work is
tracked as a conductor roadmap task that names the target PR, not as its own
independent Worker/Reviewer cycle) — see AGENTS.md's "Cross-repo tasks"
section.

Roles are backed by existing repo state and tooling this script composes
rather than duplicates:
  - reviewer      — run_reviewer.py's open-worker/*-branch check (conductor only),
                    plus find_reviewable_claude_prs()'s check for any other open
                    conductor PR (e.g. claude/*) whose CI is fully green and that
                    has sat untouched for --pr-grace-minutes — a real reviewable
                    PR isn't only ever opened from a worker/* branch (conductor/t-083)
  - workflow-medic — find_failing_scheduled_workflows()'s check, across
                    --watched-workflows (default: seven scheduled workflows
                    picked deliberately, not "watch everything" — see
                    DEFAULT_WATCHED_WORKFLOWS's comment for which ones and
                    why, and which were left out on purpose), for
                    --workflow-fail-threshold (or a --workflow-fail-thresholds
                    per-workflow override, e.g. daily-digest.yml's lower bar)
                    or more consecutive completed runs with a non-success
                    conclusion — a scheduled workflow failing loudly on every
                    run but with nothing surfacing that beyond the raw
                    Actions log (conductor/t-102, widened in t-104)
  - pr-medic      — non-draft open PRs, across every repo in --repos, whose CI
                    is red AND stale (no push in --pr-stale-hours despite
                    failing) — an error nobody is actively fixing, as opposed
                    to a PR mid-fix or a deliberately parked human-gated draft
  - branch-medic  — the STRANDED tier (unique unmerged commits, older than
                    --branch-stale-hours) across every repo in --repos — for
                    conductor this is literally branch_janitor.py's own
                    classifier, which deliberately never auto-acts on this
                    tier itself ("a human/session rescues it"); for other
                    repos it's the API-driven equivalent below
  - daily-creative — a recurring task marked `daily_commitment: true`
                    whose `daily_last_checked` is before today's Pacific
                    calendar date. This is the explicit "make something today"
                    lane: it outranks audits and ordinary backlog pickup, while
                    review and broken-work recovery remain ahead of it.
  - site-auditor  — the weekly site audit (projects/global-ui/SITE-AUDIT-
                    AGENT.md) is overdue: no AUDIT-REPORT-<date>.md exists, or
                    the newest one is older than --audit-stale-days (default
                    7). Folds global-ui/t-016's originally-planned dedicated
                    Claude Code Remote Trigger into this same self-assigning
                    system instead — the audit now rides on whichever trigger
                    fires next (Worker/Reviewer-family, already far more
                    frequent than weekly) rather than needing a brand-new,
                    separately-approved platform trigger of its own.
  - worker        — run_worker.py's ready-task check (conductor only)
  - stale-recurring — find_stale_recurring_tasks()'s check: a `recurring: true`
                    task (across active/continuous roadmaps) whose most recent
                    `RAN <date>`/`NO-OP <date>` note marker or `updated:` bump
                    (whichever is later) is >= --recurring-stale-days old
                    (default 3). Lowest-priority soft signal (conductor/t-118)
                    — only wins when nothing above it, including a genuine
                    ready_task, already claims the cycle; a stale recurring
                    task is always ALSO pickable as an ordinary ready task, so
                    this never preempts real new work. Exists because a
                    continuous-lifecycle project's recurring task (e.g.
                    animation-manager/t-006) sits after every `active` project
                    in priority order, so as long as active work keeps
                    draining, ordinary worker selection can go weeks without
                    ever reaching it — the exact 2026-07-29 -> 2026-08-12 gap
                    that had no check ever surfacing it.
                    `stale_recurring_tasks`/`stale_recurring_task_count` are
                    reported in the output regardless of which role wins, so a
                    caller can see staleness even when `worker` won instead.
  - idle          — none of the above. NEVER a stopping point (Silas,
                    2026-09-29: "there ALWAYS should be" something to do).
                    The output carries `idle_ladder`, the ordered creative/
                    maintenance fallback from AGENTS.md "Never idle: the
                    fallback ladder"; the session walks it and ships one unit.
  - reviewer-uncertain — worker/idle/stale-recurring would have won, but
                    github_api_unreachable is true, so the reviewer/workflow-
                    medic/pr-medic/branch-medic checks above never got real
                    signal (conductor/t-115). Not a fresh branch of the
                    decision order — a downgrade applied to whichever of
                    worker/idle/stale-recurring would have otherwise won, once
                    the GitHub-backed checks it beat are known-unreliable.
                    `underlying_role`/`underlying_reason` carry what
                    select_role() would have returned had the API been
                    reachable.

Decision order (first match wins) — reviewing fresh work stays highest
leverage (keeps the pipeline flowing); a silently-failing scheduled workflow
recovers shared automation everything else depends on (conductor/t-102: the
2026-08-05 ai-art-academy/t-010 stuck-rearm incident sat failing on every
`process-task-events.yml` run for hours before a manual sweep noticed) before
a single broken PR, which in turn recovers value already in flight before
archaeology on stale branches; the audit is time-boxed (must happen roughly
weekly regardless of other queue state) so it outranks fresh ready-task
pickup once overdue, but never preempts anything already broken or
reviewable; idle falls through last:
  1. actionable worker PR/branch > 0           -> reviewer
     (pending-CI review PRs do not preempt independent production work)
  2. failing_scheduled_workflow_count > 0     -> workflow-medic
  3. red_stale_pr_count > 0                   -> pr-medic
  4. stranded_branch_count > 0                -> branch-medic
  5. semantic review due within one day      -> roadmap-intent-auditor
  6. due_daily_commitment_count > 0           -> daily-creative
  7. site_audit_overdue                       -> site-auditor
  8. ready_task exists                        -> worker
  9. stale_recurring_task_count > 0           -> stale-recurring
  10. none of the above                       -> idle
  Then (conductor/t-115, extended by t-118/t-020): if the winner is daily-creative/
  worker/idle/stale-recurring AND github_api_unreachable is true, downgrade that result to
  reviewer-uncertain — steps 1-4 above never got real GitHub-backed signal, so
  a roadmap-only winner by default isn't safe to trust as-is.

This intentionally does not call OpenAI, Claude, or any other model API — same
contract as the scripts it composes. Real role-appropriate work still happens
in the actual session, following AGENTS.md's "Role assignment" section, and
uses the session's own GitHub MCP tools to act (this script only recommends).

Direct api.github.com calls from an interactive sandbox session may 403
regardless of token (a known, pre-existing egress limitation shared with
ci_janitor.py and check_pr_merged_drift.py) — this script is written to run
cleanly from a GitHub Actions job with open egress; every network call
degrades to skipping that one check (never crashes) when the API is
unreachable, same as those two scripts.

conductor/t-084: because that degradation is silent to anything reading only
the returned JSON (the warning only ever went to stderr), the output also
carries `github_api_unreachable` (bool) and `github_api_unreachable_detail`
(str | None) — true whenever GITHUB_TOKEN was missing or any api.github.com
call failed this run, so a caller can tell "checked GitHub, found nothing"
apart from "couldn't check GitHub, treated it as nothing" before trusting a
`role: worker`/`idle` recommendation as complete.

Usage:
  python scripts/select_role.py [--dry-run]
  python scripts/select_role.py --repos silasfelinus/conductor,silasfelinus/kind_robots,silasfelinus/Kapowarr,silasfelinus/cthulhuquarium
  python scripts/select_role.py --pr-stale-hours 6 --branch-stale-hours 24

Env:
  KR_API_TOKEN  optional; forwarded to run_worker.py's queue summary
  GITHUB_TOKEN  optional; enables the workflow-medic/pr-medic/cross-repo
                branch-medic checks (skipped, not crashed, if absent or
                unreachable)
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# Allow `python scripts/select_role.py` (sys.path[0] == scripts/) as well as
# `import scripts.select_role` / `python -m scripts.select_role` (repo root on
# sys.path) — both are used, by the CLI usage above and by tests respectively.
_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import scripts.art_queue_health as art_queue_health
import scripts.branch_janitor as branch_janitor
import scripts.check_gate_legitimacy as check_gate_legitimacy
import scripts.run_reviewer as run_reviewer
import scripts.run_worker as run_worker
from scripts.roadmap_claims import task_is_resting

GITHUB_API = 'https://api.github.com'

# Tracks GitHub API reachability across all _gh_request() calls made during a
# single select_role() invocation. Reset at the start of select_role() and
# read at the end (conductor/t-084): the JSON output previously had no way to
# distinguish "checked GitHub, found nothing" from "couldn't reach GitHub,
# treated it as nothing" -- a caller that only captures the returned JSON
# (not stderr) could trust a `role: worker`/`idle` recommendation that was
# actually built on silently-skipped signals.
_unreachable_urls: list[str] = []


# Per-run GET cache, active only inside select_role(): the same open-PR list is
# otherwise fetched up to four times per repo (pending reviews, red PRs,
# reviewable PRs, stranded branches), and an unreachable URL is retried.
_request_cache: dict[str, object | None] | None = None


def _reset_github_reachability_tracking() -> None:
    _unreachable_urls.clear()

# The repo this script's own checkout belongs to — the one branch_janitor.py's
# local-git commands (git branch -r, git log) actually reach. Any other repo
# in DEFAULT_REPOS is checked via the GitHub API instead (see module docstring).
LOCAL_REPO = 'silasfelinus/conductor'
DEFAULT_REPOS = (
    'silasfelinus/conductor',
    'silasfelinus/kind_robots',
    'silasfelinus/Kapowarr',
    'silasfelinus/cthulhuquarium',
)
# Only cthulhuquarium still uses a non-main default. Keep this explicit so
# branch-medic's compare call doesn't silently 404 and skip every stale branch.
REPO_BASE_BRANCHES = {'silasfelinus/cthulhuquarium': 'master'}

DEFAULT_PR_STALE_HOURS = 3.0
# Grace period before a green, open claude/* PR is considered reviewable --
# short enough to not sit unreviewed for long, but long enough that a session
# still actively pushing to its own branch isn't immediately flagged as
# something else needs to review it (conductor/t-083).
DEFAULT_PR_GRACE_MINUTES = 5.0
# conductor/t-220: a worker PR whose CI has looked "pending" for this long is
# treated as stuck (commit_combined_state also reports 'pending' when a head has
# no check runs at all) and is handed back to the reviewer lane.
STALE_PENDING_CI_MINUTES = 90.0
DEFAULT_BRANCH_STALE_HOURS = branch_janitor.DEFAULT_STALE_HOURS
DEFAULT_PREFIXES = branch_janitor.DEFAULT_PREFIXES

# process-task-events.yml is the task queue's own cron-driven processor
# (task-events/*.yaml -> roadmap.yaml); a session's own AGENTS.md-driven work
# depends on it having actually run, but a scheduled workflow's failure
# otherwise only shows up in the Actions tab (conductor/t-102). Extensible to
# other scheduled workflows via --watched-workflows; only this one was watched
# by default at first, since it was the one that had actually caused a
# silent-failure incident so far (the 2026-08-05 ai-art-academy/t-010
# stuck-rearm).
#
# conductor/t-104 (2026-08-08) widened this deliberately after workflow-medic
# caught its first live incident for real: hourly-conductor.yml had failed
# EVERY run for 2+ days (a single stuck dream-cycle proposal whose Facet
# catalog was missing an alias row, so `apply_daily_dream_facets.py` retried
# and re-failed it forever -- see that script's `partial_new` vs
# `partial_persisting` split, added the same day, which stops a single
# already-reported stuck proposal from re-failing every run once it's known).
# That confirmed the class of risk this role exists for, so t-104 added the
# other `schedule:`-triggered workflows whose failure mode is unambiguous
# (routine hygiene/pipeline jobs that are expected to succeed almost always):
# branch-janitor.yml, ci-janitor.yml, process-color-art-events.yml,
# daily-digest.yml (lower threshold -- see DEFAULT_WORKFLOW_FAIL_THRESHOLDS,
# it only runs once/day so 3 misses in a row is 3 real digest-less days), and
# monster-recast-art-jobs.yml (has a real multi-day failure-streak history,
# not just theoretical risk).
#
# Deliberately NOT added:
#   - auto-art-generate.yml: its non-success streak is dominated by
#     `cancelled` (rapid push/schedule triggers superseding in-flight runs),
#     not `failure` -- consecutive_failing_runs() treats any non-success as
#     part of the streak, so this would page constantly on benign concurrency
#     noise, not real breakage.
#   - security-audit.yml / roadmap-audit.yml: both are pull_request-event
#     driven, and a "failure" conclusion there can legitimately mean a real
#     finding was caught (working as intended) rather than the workflow
#     itself being broken. They need a smarter alert that reads *why* a run
#     failed, not a naive consecutive-non-success counter.
#   - daily-digest-retry.yml: too new (a handful of runs total as of
#     2026-08-08) to have an established noise baseline yet -- revisit once
#     it accumulates real history.
DEFAULT_WATCHED_WORKFLOWS = (
    'process-task-events.yml',
    'hourly-conductor.yml',
    'branch-janitor.yml',
    'ci-janitor.yml',
    'process-color-art-events.yml',
    'daily-digest.yml',
    'monster-recast-art-jobs.yml',
)
DEFAULT_WORKFLOW_FAIL_THRESHOLD = 3
# Per-workflow overrides for the rare case a flat threshold is wrong for that
# workflow's own cadence. daily-digest.yml only runs ~once/day, so waiting for
# 3 consecutive misses (the global default) means 3 real digest-less days
# before anyone notices; every other watched workflow runs hourly-or-more
# often, where the global default's noise/latency trade-off already holds.
DEFAULT_WORKFLOW_FAIL_THRESHOLDS: dict[str, int] = {
    'daily-digest.yml': 2,
}

# projects/global-ui/SITE-AUDIT-AGENT.md's weekly report drop -- this repo's
# own local checkout, no API needed, same as branch_janitor.py's local checks.
AUDIT_REPORTS_DIR = _REPO_ROOT / 'projects' / 'global-ui'
AUDIT_REPORT_RE = re.compile(r'^AUDIT-REPORT-(\d{4}-\d{2}-\d{2})\.md$')
DEFAULT_AUDIT_STALE_DAYS = 7.0


def _gh_request(url: str, token: str) -> object | None:
    if _request_cache is not None and url in _request_cache:
        return _request_cache[url]
    data = _gh_request_uncached(url, token)
    if _request_cache is not None:
        _request_cache[url] = data
    return data


def _gh_request_uncached(url: str, token: str) -> object | None:
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'conductor-select-role/1.0',
    }
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read())
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as error:
        print(f'[select-role] GitHub API unreachable for {url} ({error}); skipping', file=sys.stderr)
        _unreachable_urls.append(url)
        return None


# --- pr-medic: open PRs with red, stale CI (any repo) ----------------------


def list_open_prs(repo: str, token: str) -> list[dict]:
    data = _gh_request(f'{GITHUB_API}/repos/{repo}/pulls?state=open&per_page=100', token)
    return data if isinstance(data, list) else []


# Conclusions that mean a completed check run is red. Deliberately excludes
# 'skipped'/'neutral' (routinely-skipped jobs, e.g. a matrix entry gated on a
# path filter, must not make an otherwise-green commit look failed).
_BAD_CHECK_CONCLUSIONS = {'failure', 'timed_out', 'cancelled', 'action_required'}


def commit_combined_state(repo: str, sha: str, token: str) -> str | None:
    """Combined CI state for a commit's GitHub Actions check runs.

    conductor/t-154: this used to read the classic `/commits/{sha}/status`
    endpoint, which only reflects legacy "status" API providers. This repo's
    CI is entirely GitHub Actions check-runs, which never post to that
    endpoint -- confirmed by direct reproduction, every commit checked
    returned `{"state": "pending", "total_count": 0}` regardless of its
    actual, real check-run outcome. That silently broke both callers of this
    function: `find_red_stale_prs_in_repo` (only fires on 'failure'/'error')
    and `find_reviewable_claude_prs` (only fires on 'success') each always
    saw 'pending' and could never fire, for any PR, in this repo, ever.

    Paginates `/commits/{sha}/check-runs` instead and folds every run's
    status/conclusion into one of:
      - 'pending' — any run not yet `completed`, or no runs reported at all
        (the same conservative default the old empty-status case had).
      - 'failure' — every run is `completed` and at least one concluded
        something in `_BAD_CHECK_CONCLUSIONS`.
      - 'success' — every run is `completed` with no bad conclusion.
    Returns None only on a request failure (network/API error) — the same
    "don't know, not merely empty" contract the old implementation had.
    """
    check_runs: list[dict] = []
    page = 1
    while page <= 10:  # 1000 check runs is far past any real PR's count
        data = _gh_request(
            f'{GITHUB_API}/repos/{repo}/commits/{sha}/check-runs?per_page=100&page={page}',
            token,
        )
        if not isinstance(data, dict):
            return None
        batch = data.get('check_runs')
        if not isinstance(batch, list):
            return None
        check_runs.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    if not check_runs:
        return 'pending'

    # GitHub can retain superseded check runs after a rerun on the same head.
    # A stale failed attempt must not poison the current verdict when a newer
    # run of that same check completed successfully. Collapse duplicate check
    # names to their newest run before folding state.
    latest_by_check: dict[tuple[str, str], dict] = {}
    unnamed_runs: list[dict] = []
    for run in check_runs:
        if not run.get('name'):
            unnamed_runs.append(run)  # nothing to dedupe on: judge every one
            continue
        app = run.get('app') or {}
        key = (str(run.get('name') or ''), str(app.get('slug') or app.get('id') or ''))
        previous = latest_by_check.get(key)
        if previous is None or int(run.get('id') or 0) > int(previous.get('id') or 0):
            latest_by_check[key] = run

    current_runs = list(latest_by_check.values()) + unnamed_runs
    if any(run.get('status') != 'completed' for run in current_runs):
        return 'pending'
    if any(run.get('conclusion') in _BAD_CHECK_CONCLUSIONS for run in current_runs):
        return 'failure'
    return 'success'


def split_pending_worker_reviews(
    branches: list[dict],
    repo: str,
    token: str,
    *,
    stale_minutes: float = STALE_PENDING_CI_MINUTES,
    now: datetime | None = None,
) -> tuple[list[dict], list[dict]]:
    """Do not consume a reviewer session merely to watch queued PR checks.

    An orphan worker branch still needs rescue, and a worker PR with completed
    green or red checks still needs review. Only an OPEN PR with actively
    pending CI is handed off to the production pipeline. If GitHub cannot
    establish its state, prefer reviewer over a potentially unsafe new claim.

    conductor/t-220: 'pending' also means "no check runs at all", so a PR
    whose CI never starts would otherwise leave the reviewer lane forever.
    A pending PR untouched (`updated_at`) for `stale_minutes` or more, or
    with no parseable `updated_at`, is treated as actionable.
    """
    now = now or datetime.now(timezone.utc)
    if not branches or not token:
        return branches, []

    before_errors = len(_unreachable_urls)
    pull_requests = list_open_prs(repo, token)
    if len(_unreachable_urls) != before_errors:
        return branches, []

    by_branch: dict[str, dict] = {}
    for pr in pull_requests:
        head = pr.get('head') or {}
        name = head.get('ref')
        origin = (head.get('repo') or {}).get('full_name')
        if name and (not origin or origin == repo):
            by_branch[str(name)] = pr

    actionable: list[dict] = []
    pending: list[dict] = []
    for branch in branches:
        pr = by_branch.get(str(branch.get('branch') or ''))
        if not pr or pr.get('draft'):
            actionable.append(branch)
            continue
        sha = (pr.get('head') or {}).get('sha')
        status = commit_combined_state(repo, str(sha), token) if sha else None
        if status == 'pending' and not _pending_ci_is_stale(pr, now, stale_minutes):
            pending.append({
                **branch,
                'pr_number': pr.get('number'),
                'head_sha': sha,
                'ci_state': status,
            })
        else:
            actionable.append(branch)
    return actionable, pending


PENDING_PR_LOOKUP_CHECKED = 'checked'
PENDING_PR_LOOKUP_NO_BRANCHES = 'no-worker-branches'
PENDING_PR_LOOKUP_NO_TOKEN = 'skipped-no-token'
PENDING_PR_LOOKUP_API_ERROR = 'skipped-api-error'


def pending_worker_pr_lookup_state(branches: list[dict], token: str, api_failed: bool) -> str:
    """conductor/t-223: say whether pending_worker_pr_count is real.

    split_pending_worker_reviews returns early without a token (the normal
    sandbox state) or on an API failure, so a count of 0 can mean "not
    checked" rather than "no open PR". Callers must look the branch's PR up
    some other way (GitHub MCP / gh api) when this is not 'checked'.
    """
    if not branches:
        return PENDING_PR_LOOKUP_NO_BRANCHES
    if not token:
        return PENDING_PR_LOOKUP_NO_TOKEN
    if api_failed:
        return PENDING_PR_LOOKUP_API_ERROR
    return PENDING_PR_LOOKUP_CHECKED


def _pending_ci_is_stale(pr: dict, now: datetime, stale_minutes: float) -> bool:
    updated_at = pr.get('updated_at')
    try:
        touched = datetime.strptime(str(updated_at), '%Y-%m-%dT%H:%M:%SZ').replace(
            tzinfo=timezone.utc
        )
    except (TypeError, ValueError):
        return True  # unknown age: fail safe toward review
    return (now - touched).total_seconds() / 60.0 >= stale_minutes


def find_red_stale_prs_in_repo(
    repo: str,
    token: str,
    *,
    stale_hours: float = DEFAULT_PR_STALE_HOURS,
    now: datetime | None = None,
) -> list[dict]:
    """Non-draft open PRs in `repo` whose latest commit's combined CI status
    is failure/error AND hasn't been pushed to in `stale_hours` — i.e. broken
    and NOT currently being iterated on. Draft is the explicit parking signal
    for intentionally human-gated or otherwise non-actionable PRs, so drafts
    never monopolize pr-medic while routine branch cleanup waits behind them."""
    if not token:
        return []

    now = now or datetime.now(timezone.utc)
    flagged: list[dict] = []
    for pr in list_open_prs(repo, token):
        if pr.get('draft'):
            continue
        head = pr.get('head') or {}
        sha = head.get('sha')
        updated_at = pr.get('updated_at')
        if not sha or not updated_at:
            continue

        state = commit_combined_state(repo, sha, token)
        if state not in ('failure', 'error'):
            continue

        pushed_at = datetime.strptime(updated_at, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
        age_hours = (now - pushed_at).total_seconds() / 3600.0
        if age_hours < stale_hours:
            continue  # still being actively iterated on, not an orphaned error

        flagged.append({
            'repo': repo,
            'number': pr.get('number'),
            'title': pr.get('title'),
            'html_url': pr.get('html_url'),
            'ci_state': state,
            'stale_hours': round(age_hours, 1),
        })

    return flagged


def find_red_stale_prs(
    repos: list[str],
    token: str,
    *,
    stale_hours: float = DEFAULT_PR_STALE_HOURS,
    now: datetime | None = None,
) -> list[dict]:
    """Aggregate find_red_stale_prs_in_repo() across every repo in `repos`."""
    flagged: list[dict] = []
    for repo in repos:
        flagged.extend(find_red_stale_prs_in_repo(repo, token, stale_hours=stale_hours, now=now))
    return flagged


# --- workflow-medic: a scheduled workflow failing run after run, unnoticed --


def workflow_runs_api(repo: str, workflow_file: str, token: str, *, per_page: int = 10) -> list[dict]:
    """Most recent runs of `workflow_file` (e.g. 'process-task-events.yml'),
    newest first -- the same order the Actions API itself returns them in."""
    encoded = urllib.parse.quote(workflow_file, safe='')
    data = _gh_request(
        f'{GITHUB_API}/repos/{repo}/actions/workflows/{encoded}/runs?per_page={per_page}',
        token,
    )
    if not isinstance(data, dict):
        return []
    runs = data.get('workflow_runs')
    return runs if isinstance(runs, list) else []


def consecutive_failing_runs(runs: list[dict]) -> int:
    """Count a non-success streak from the most recent run backward. Only
    `status: completed` runs carry a real `conclusion` -- a run still queued
    or in_progress hasn't reported a result yet, so it's skipped rather than
    breaking or extending the streak. Stops at the first completed run whose
    conclusion is 'success'; `cancelled` runs (concurrency supersession) are skipped (a scheduled workflow that's recovered stops
    counting as failing, even if an older run in the same page failed)."""
    count = 0
    for run in runs:
        if run.get('status') != 'completed':
            continue
        if run.get('conclusion') == 'cancelled':
            # Superseded by a newer push/schedule via the concurrency group:
            # no result, so neither breaks nor extends the streak.
            continue
        if run.get('conclusion') == 'success':
            break
        count += 1
    return count


def find_failing_scheduled_workflows(
    repo: str,
    token: str,
    *,
    workflow_files: tuple[str, ...] = DEFAULT_WATCHED_WORKFLOWS,
    fail_threshold: int = DEFAULT_WORKFLOW_FAIL_THRESHOLD,
    fail_thresholds: dict[str, int] | None = None,
) -> list[dict]:
    """Watched workflows in `repo` with >= threshold consecutive completed
    runs that didn't succeed -- a scheduled job that's been quietly failing on
    every tick, as opposed to one isolated blip (conductor/t-102). Each
    workflow uses its own entry in `fail_thresholds` if present, else the
    flat `fail_threshold` (conductor/t-104 -- cadence varies enough between
    watched workflows, e.g. hourly vs. once-daily, that one flat number is
    not always right).
    """
    if not token:
        return []

    fail_thresholds = fail_thresholds or {}
    flagged: list[dict] = []
    for workflow_file in workflow_files:
        runs = workflow_runs_api(repo, workflow_file, token)
        if not runs:
            continue

        threshold = fail_thresholds.get(workflow_file, fail_threshold)
        streak = consecutive_failing_runs(runs)
        if streak < threshold:
            continue

        latest = runs[0]
        flagged.append({
            'repo': repo,
            'workflow': workflow_file,
            'consecutive_failures': streak,
            'fail_threshold': threshold,
            'last_run_conclusion': latest.get('conclusion'),
            'last_run_status': latest.get('status'),
            'last_run_url': latest.get('html_url'),
        })

    return flagged


# --- reviewer: green, open non-worker/* PRs (e.g. claude/*) awaiting a look -


def find_reviewable_claude_prs(
    repo: str,
    token: str,
    *,
    grace_minutes: float = DEFAULT_PR_GRACE_MINUTES,
    now: datetime | None = None,
) -> list[dict]:
    """Non-draft open PRs in `repo` whose head branch is NOT `worker/*`
    (those are already covered by run_reviewer.remote_worker_branches()'s fast
    local-git check), whose latest commit's combined CI status is green, and
    that have sat untouched for at least `grace_minutes` -- long enough that
    its own author is unlikely to still be actively pushing to it.

    Draft PRs are intentionally parked and are therefore not reviewer work
    until their author marks them ready again.

    Fixes conductor/t-083: a fully-green, reversible, bookkeeping-only PR
    opened from a `claude/*` branch sat open on conductor for roughly an hour
    because select_role.py's reviewer signal only ever looked at `worker/*`
    branches, so a real reviewable PR from any other branch naming went
    unnoticed. This does NOT decide anything about merging -- it only
    surfaces the PR as a candidate for a session to look at, same as
    run_reviewer.py's own worker/* check."""
    if not token:
        return []

    now = now or datetime.now(timezone.utc)
    flagged: list[dict] = []
    for pr in list_open_prs(repo, token):
        if pr.get('draft'):
            continue
        head = pr.get('head') or {}
        ref = head.get('ref') or ''
        sha = head.get('sha')
        updated_at = pr.get('updated_at')
        if not sha or not updated_at or ref.startswith('worker/'):
            continue

        state = commit_combined_state(repo, sha, token)
        if state != 'success':
            continue

        pushed_at = datetime.strptime(updated_at, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
        age_minutes = (now - pushed_at).total_seconds() / 60.0
        if age_minutes < grace_minutes:
            continue  # still fresh -- author may still be actively pushing

        flagged.append({
            'repo': repo,
            'number': pr.get('number'),
            'title': pr.get('title'),
            'html_url': pr.get('html_url'),
            'branch': ref,
            'ci_state': state,
            'age_minutes': round(age_minutes, 1),
        })

    return flagged


# --- branch-medic: stranded branches, local (conductor) or API (elsewhere) -


def find_stranded_branches_local(*, stale_hours: float = DEFAULT_BRANCH_STALE_HOURS) -> list[str]:
    """LOCAL_REPO's STRANDED tier from branch_janitor.py's own classifier —
    unique unmerged commits, old enough that nobody's actively pushing to
    them, but never auto-deleted (could be real un-PR'd work). Local git
    only — fast, no API calls, no rate limit."""
    branches = branch_janitor.list_remote_branches(branch_janitor.DEFAULT_PREFIXES)
    plan = branch_janitor.classify(
        branches,
        is_merged_fn=branch_janitor.is_merged,
        age_fn=branch_janitor.branch_age_hours,
        force_set=set(),
        stale_hours=stale_hours,
    )
    return plan[branch_janitor.STRANDED]


def list_branches_api(repo: str, token: str, prefixes: tuple[str, ...]) -> list[dict]:
    data = _gh_request(f'{GITHUB_API}/repos/{repo}/branches?per_page=100', token)
    if not isinstance(data, list):
        return []
    return [b for b in data if isinstance(b, dict) and str(b.get('name', '')).startswith(prefixes)]


def branch_commit_date_api(repo: str, sha: str, token: str) -> datetime | None:
    data = _gh_request(f'{GITHUB_API}/repos/{repo}/commits/{sha}', token)
    if not isinstance(data, dict):
        return None
    date_str = (((data.get('commit') or {}).get('committer') or {}).get('date'))
    if not date_str:
        return None
    return datetime.strptime(date_str, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)


def is_branch_merged_api(repo: str, branch: str, token: str, *, base: str = 'main') -> bool | None:
    """True if `branch` has no commits `base` doesn't already have (merged or
    a no-op), via the compare API's `status` field. None if the comparison
    itself couldn't be determined (network failure) — treated as "don't know,
    don't flag" by the caller, never as "assume merged"."""
    encoded_branch = urllib.parse.quote(branch, safe='')
    data = _gh_request(f'{GITHUB_API}/repos/{repo}/compare/{base}...{encoded_branch}', token)
    if not isinstance(data, dict):
        return None
    status = data.get('status')
    if status in ('identical', 'behind'):
        return True
    if status in ('ahead', 'diverged'):
        return False
    return None


def find_stranded_branches_remote(
    repo: str,
    token: str,
    *,
    prefixes: tuple[str, ...] = DEFAULT_PREFIXES,
    stale_hours: float = DEFAULT_BRANCH_STALE_HOURS,
    now: datetime | None = None,
) -> list[dict]:
    """API-driven equivalent of branch_janitor.py's STRANDED tier, for a repo
    with no guaranteed local checkout. Same precedence as
    branch_janitor.classify(): merged or undetermined branches are never
    flagged; only branches confirmed to have unique commits AND old enough are
    STRANDED. The compare base follows REPO_BASE_BRANCHES for repos whose
    default branch is not `main` (currently cthulhuquarium -> `master`)."""
    if not token:
        return []

    now = now or datetime.now(timezone.utc)
    base = REPO_BASE_BRANCHES.get(repo, 'main')
    stranded: list[dict] = []
    # A branch with an open PR is already in review (or deliberately parked at
    # a human gate) -- it is not stranded, so branch-medic must not re-flag it.
    open_pr_heads = {
        (pr.get('head') or {}).get('ref') for pr in list_open_prs(repo, token)
    }
    for branch in list_branches_api(repo, token, prefixes):
        if branch.get('name') in open_pr_heads:
            continue
        name = branch.get('name')
        sha = (branch.get('commit') or {}).get('sha')
        if not name or not sha:
            continue

        merged = is_branch_merged_api(repo, name, token, base=base)
        if merged in (True, None):
            continue  # merged, or undetermined -- never flag on an unknown

        committed_at = branch_commit_date_api(repo, sha, token)
        if committed_at is None:
            continue  # can't confirm age -- don't guess

        age_hours = (now - committed_at).total_seconds() / 3600.0
        if age_hours < stale_hours:
            continue

        stranded.append({'repo': repo, 'branch': name, 'stale_hours': round(age_hours, 1)})

    return stranded


def find_stranded_branches(
    repos: list[str],
    token: str,
    *,
    stale_hours: float = DEFAULT_BRANCH_STALE_HOURS,
    now: datetime | None = None,
) -> list[dict]:
    """Aggregate stranded branches across every repo in `repos` — LOCAL_REPO
    via fast local git, everything else via the GitHub API."""
    stranded: list[dict] = []
    for repo in repos:
        if repo == LOCAL_REPO:
            stranded.extend(
                {'repo': repo, 'branch': b, 'stale_hours': None}
                for b in find_stranded_branches_local(stale_hours=stale_hours)
            )
        else:
            stranded.extend(
                find_stranded_branches_remote(repo, token, stale_hours=stale_hours, now=now)
            )
    return stranded


# --- site-auditor: is the weekly SITE-AUDIT-AGENT.md run overdue? ----------


def find_last_audit_report(reports_dir: Path = AUDIT_REPORTS_DIR) -> tuple[str, date] | None:
    """Most recent AUDIT-REPORT-<YYYY-MM-DD>.md in `reports_dir`, or None if
    the audit has never run. Purely a filename-date parse -- no git history
    walk needed, since the report's own name IS the date it ran."""
    if not reports_dir.is_dir():
        return None

    found: list[tuple[str, date]] = []
    for path in reports_dir.iterdir():
        match = AUDIT_REPORT_RE.match(path.name)
        if match:
            found.append((path.name, date.fromisoformat(match.group(1))))

    if not found:
        return None
    return max(found, key=lambda item: item[1])


def site_audit_status(
    *,
    reports_dir: Path = AUDIT_REPORTS_DIR,
    stale_days: float = DEFAULT_AUDIT_STALE_DAYS,
    today: date | None = None,
) -> dict[str, object]:
    """Never-run counts as maximally overdue (stale_days is a lower bound,
    not a grace period for a first run that's never happened)."""
    today = today or datetime.now(timezone.utc).date()
    last = find_last_audit_report(reports_dir)

    if last is None:
        return {'overdue': True, 'last_report': None, 'days_since': None}

    name, report_date = last
    days_since = (today - report_date).days
    return {'overdue': days_since >= stale_days, 'last_report': name, 'days_since': days_since}


# --- stale-recurring: a `recurring: true` task hasn't run in N days --------

# conductor/t-118 (kaizen from PR #2248, animation-manager/t-006): a
# `recurring: true` task's cadence depends entirely on some rotation/session
# happening to land on its project on a given day. Continuous-lifecycle
# projects (e.g. animation-manager) sit after every `active` project in
# ordered_workable_slugs(), so as long as any active project has ready,
# non-gated work -- which is nearly always true given this repo's current
# backlog -- run_worker.find_ready_task() never even reaches a continuous
# project's recurring task, regardless of how long it's gone unrun. t-006
# itself stayed `status: ready` the entire 2026-07-29 -> 2026-08-12 gap; the
# problem was never selectability, it was that nothing flagged the gap.
#
# Most recurring tasks self-report each cycle with a `RAN <date>` (or, for a
# no-op cycle that still counts as "checked", `NO-OP <date>`) marker appended
# to their `note:` field -- see animation-manager/t-006's history. Not every
# recurring task follows that convention (e.g. model-builder/t-029 relies on
# its `updated:` field being bumped every real cycle instead). Per t-118's
# own scope note ("check both before picking one"), this reads both signals
# and takes whichever is more recent -- either one being fresh is enough to
# call the task not-stale.
RECURRING_MARKER_RE = re.compile(r'\b(?:RAN|NO-OP)\s+(\d{4}-\d{2}-\d{2})')
DEFAULT_RECURRING_STALE_DAYS = 3.0
PACIFIC_TZ = ZoneInfo('America/Los_Angeles')


def _extract_date(text: str) -> date | None:
    """First YYYY-MM-DD found in `text`, tolerant of stray quoting (e.g.
    `updated: '''2026-08-14T09:36:21Z'''`, a pre-existing YAML quoting quirk
    elsewhere in this repo's roadmaps that round-trips through PyYAML as the
    literal string "'2026-08-14T09:36:21Z'", quotes included)."""
    match = re.search(r'(\d{4}-\d{2}-\d{2})', text)
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(1))
    except ValueError:
        return None


def last_recurring_activity(task: dict) -> date | None:
    """Most recent evidence this `recurring: true` task actually ran a real
    cycle: the latest `RAN`/`NO-OP <date>` marker in its note, or its
    `updated:` field's date, whichever is later. None if neither is present
    or parseable -- treated by the caller as maximally stale, same
    convention as site_audit_status()'s never-run case."""
    candidates: list[date] = []

    note = task.get('note')
    if isinstance(note, str):
        for match in RECURRING_MARKER_RE.finditer(note):
            try:
                candidates.append(date.fromisoformat(match.group(1)))
            except ValueError:
                continue

    updated = task.get('updated')
    if isinstance(updated, str):
        parsed = _extract_date(updated)
        if parsed:
            candidates.append(parsed)

    return max(candidates) if candidates else None


def find_due_daily_commitments(
    roadmaps: list[dict],
    *,
    today: date | None = None,
) -> list[dict]:
    """Return ready recurring tasks whose once-per-Pacific-day check is due.

    A daily commitment carries two explicit dates:
    - daily_last_checked: every completed daily attempt, including an honest no-op.
    - daily_last_completed: only a successful creation/shipment.

    Selection keys off last_checked so one impossible/no-op day does not monopolize
    every session. Product reporting can still use last_completed/release provenance
    to make a missed creation goal visible.
    """
    today = today or datetime.now(timezone.utc).astimezone(PACIFIC_TZ).date()
    due: list[dict] = []

    for roadmap in roadmaps:
        project = roadmap.get('_project')
        for task in roadmap.get('tasks', []):
            if not isinstance(task, dict) or not task.get('daily_commitment'):
                continue
            if not task.get('recurring') or task.get('status') != 'ready':
                continue

            raw_checked = task.get('daily_last_checked')
            last_checked = _extract_date(str(raw_checked)) if raw_checked is not None else None
            if last_checked is not None and last_checked >= today:
                continue

            raw_completed = task.get('daily_last_completed')
            last_completed = (
                _extract_date(str(raw_completed)) if raw_completed is not None else None
            )
            due.append({
                'project': project,
                'task_id': task.get('id'),
                'title': task.get('title'),
                'last_checked': last_checked.isoformat() if last_checked else None,
                'last_completed': last_completed.isoformat() if last_completed else None,
            })

    return due


def find_stale_recurring_tasks(
    roadmaps: list[dict],
    *,
    stale_days: float = DEFAULT_RECURRING_STALE_DAYS,
    today: date | None = None,
) -> list[dict]:
    """`recurring: true`, `status: ready` tasks, across the already-workable
    (active or continuous) roadmaps `run_worker.load_roadmaps()` returns,
    whose most recent activity (see `last_recurring_activity()`) is >=
    `stale_days` old.

    Restricted to `status: ready` deliberately, not just not-done: a
    recurring task sitting at `needs-human`/`waiting`/`claimed`/`review` is
    blocked on something other than a session picking it up (a human gate,
    an in-flight claim, an open PR) — surfacing it here as though it's
    unattended, actionable work would be misleading, and per t-118's own
    framing ("a stale recurring task can always be picked up as an ordinary
    ready task too") this role only ever means to duplicate-surface work
    that IS ordinarily pickable, just currently being skipped by priority
    order."""
    today = today or datetime.now(timezone.utc).date()
    stale: list[dict] = []

    for roadmap in roadmaps:
        project = roadmap.get('_project')
        for task in roadmap.get('tasks', []):
            if not isinstance(task, dict) or not task.get('recurring'):
                continue
            if task.get('status') != 'ready':
                continue
            if task_is_resting(task):
                # Deliberately resting after no-op cycles (close_task.py --noop);
                # not stale, and waking it here would defeat the backoff.
                continue

            last_activity = last_recurring_activity(task)
            if last_activity is None:
                days_since = None
                overdue = True
            else:
                days_since = (today - last_activity).days
                overdue = days_since >= stale_days

            if not overdue:
                continue

            stale.append({
                'project': project,
                'task_id': task.get('id'),
                'title': task.get('title'),
                'last_activity': last_activity.isoformat() if last_activity else None,
                'days_since': days_since,
            })

    return stale


# Silas, 2026-09-29: "this sounds like there is nothing to do, and there
# ALWAYS should be ... we need a fallback idle." A session that lands on
# `idle` walks these rungs top-down and ships the first one that yields a
# real unit of work. Kept in lockstep with AGENTS.md "Never idle: the
# fallback ladder" -- the prose there is authoritative, this is the
# machine-readable pointer so a caller reading only JSON still sees it.
def find_art_queue_failures(*, persist_days: int = art_queue_health.DEFAULT_PERSIST_DAYS) -> list[dict]:
    """Art queue failures an agent can fix, from ops/art-queue-health.yaml.

    Local file, no API: Auto Art Generate records it at the end of every run.
    The workflow's own conclusion cannot be the signal -- its consume steps are
    continue-on-error, and it went green on 2026-10-07 while every one of 28
    submissions was a prompt-contract 422 (and DEFAULT_WATCHED_WORKFLOWS
    deliberately leaves it out for its `cancelled` noise).
    """
    try:
        failures = art_queue_health.load()
    except Exception as error:  # noqa: BLE001 - a bad file must not break role selection
        print(f'[select-role] art queue health unreadable: {error}', file=sys.stderr)
        return []
    return art_queue_health.actionable(failures, datetime.now(timezone.utc).date(), persist_days)


def find_unrecorded_art_items() -> list[str]:
    """Unrecorded-art work only an agent can do, from ops/unrecorded-art.yaml and the
    RECOVERED ledgers (scripts/reconcile_unrecorded_art.py).

    Silas, 2026-11-11 PT: art "requested and made but not linked" must be a sweep the
    rotation owns, "so it doesn't get lost because a thread agent was killed". The hourly
    workflow records lost ids by itself; this surfaces what needs judgment: untriaged
    RECOVERED renders, a stalled workflow, or a lookup endpoint that never came up.
    Local files only, no API.
    """
    try:
        import scripts.reconcile_unrecorded_art as unrecorded
        return unrecorded.actionable(unrecorded.load_report())
    except Exception as error:  # noqa: BLE001 - a bad file must not break role selection
        print(f'[select-role] unrecorded art report unreadable: {error}', file=sys.stderr)
        return []


def find_art_choice_items() -> list[str]:
    """Chosen renders their game does not show yet, from ops/art-choices.yaml
    (scripts/sync_art_choices.py).

    Silas, 2026-12-04 PT, on /admin/art-slots: "Will my clicking these things do
    something?" and then "Yes on the conductor step that reads my choices". The hourly
    workflow reads every approved choice back and lists the ones kind_robots does not
    wire yet; delivering them is agent work. Local file only, no API.
    """
    try:
        import scripts.sync_art_choices as art_choices
        return art_choices.actionable(art_choices.load_report())
    except Exception as error:  # noqa: BLE001 - a bad file must not break role selection
        print(f'[select-role] art choices report unreadable: {error}', file=sys.stderr)
        return []


def find_gate_triage_findings() -> list[dict]:
    """needs-human gates that are really agent work (check_gate_legitimacy.py).

    Silas, 2026-09-30: *"can we get some sort of oversight so that we aren't
    allowing things to hang when its not really a human gate issue?"* The
    checker only ever finds work agents should take back, such as a dependency
    wait filed as a gate, an approved decision nobody executed, or a gate
    nobody has re-triaged in a week. So it gets a role, not just a sweep line.
    Offline only: the --live deploy check stays in the startup sweep.
    """
    try:
        return check_gate_legitimacy.check()
    except Exception as error:  # a malformed roadmap must not take role selection down
        print(f'[select-role] gate legitimacy check failed: {error}', file=sys.stderr)
        return []


IDLE_LADDER = [
    'continuous: claim any ready task in a status: continuous project (priority order), including a recurring task even if its last cycle was a no-op',
    'docket: author or improve a Daily Dream proposal (build_dream_proposal.py --check/--brief)',
    'art: drain an art/media queue or generate missing art for existing records (generated art is pre-approved)',
    'polish: turn a sweep finding into a fix -- container-log signatures, CARD COPY Facet prompts, flaky/slow checks',
    'bug-hunt: audit one active project for bugs/UX breaks against its live front end; file and fix what you find',
    'old pitches: run with an approved pitch or dream-cycle backlog outline whose work never reached a roadmap',
    'new objects: create new Kind Robots objects (characters, rewards, scenarios, bots, art collections) from existing seeds',
    'new pitches: write one new object/concept pitch in pitches/ (dedupe against every existing pitch first)',
]


def semantic_intent_review_status() -> dict[str, object]:
    """Read the current committed audit date, not a potentially stale watchdog report.

    Agent-role selection is the automatic handoff: this never contacts a model
    or requires a personal ChatGPT task to keep running.
    """
    from scripts.build_portfolio_oversight import intent_review_status

    return intent_review_status()


def select_role(**kwargs) -> dict[str, object]:
    """Pick this session's role; see _select_role_uncached for the signals."""
    global _request_cache
    _request_cache = {}
    try:
        return _select_role_uncached(**kwargs)
    finally:
        _request_cache = None


def _select_role_uncached(
    *,
    repos: list[str] | None = None,
    github_token: str = '',
    pr_stale_hours: float = DEFAULT_PR_STALE_HOURS,
    branch_stale_hours: float = DEFAULT_BRANCH_STALE_HOURS,
    audit_stale_days: float = DEFAULT_AUDIT_STALE_DAYS,
    pr_grace_minutes: float = DEFAULT_PR_GRACE_MINUTES,
    watched_workflows: tuple[str, ...] = DEFAULT_WATCHED_WORKFLOWS,
    workflow_fail_threshold: int = DEFAULT_WORKFLOW_FAIL_THRESHOLD,
    workflow_fail_thresholds: dict[str, int] | None = None,
    recurring_stale_days: float = DEFAULT_RECURRING_STALE_DAYS,
) -> dict[str, object]:
    repos = list(repos) if repos else list(DEFAULT_REPOS)
    _reset_github_reachability_tracking()

    try:
        run_reviewer.refresh_remotes()
    except Exception as error:  # pragma: no cover - network-dependent
        print(f'[select-role] remote refresh warning: {error}', file=sys.stderr)

    all_review_branches = run_reviewer.remote_worker_branches()
    errors_before_pending_lookup = len(_unreachable_urls)
    review_branches, pending_worker_prs = split_pending_worker_reviews(
        all_review_branches, LOCAL_REPO, github_token
    )
    pending_worker_pr_lookup = pending_worker_pr_lookup_state(
        all_review_branches,
        github_token,
        len(_unreachable_urls) != errors_before_pending_lookup,
    )
    reviewable_prs = find_reviewable_claude_prs(LOCAL_REPO, github_token, grace_minutes=pr_grace_minutes)
    failing_workflows = find_failing_scheduled_workflows(
        LOCAL_REPO,
        github_token,
        workflow_files=watched_workflows,
        fail_threshold=workflow_fail_threshold,
        fail_thresholds=workflow_fail_thresholds if workflow_fail_thresholds is not None else DEFAULT_WORKFLOW_FAIL_THRESHOLDS,
    )
    red_prs = find_red_stale_prs(repos, github_token, stale_hours=pr_stale_hours)
    stranded = find_stranded_branches(repos, github_token, stale_hours=branch_stale_hours)
    audit = site_audit_status(stale_days=audit_stale_days)
    semantic_intent = semantic_intent_review_status()
    roadmaps = run_worker.load_roadmaps()
    queue = run_worker.build_queue_summary(roadmaps)
    ready_task = queue.get('ready_task')
    due_daily = find_due_daily_commitments(roadmaps)
    stale_recurring = find_stale_recurring_tasks(roadmaps, stale_days=recurring_stale_days)
    gate_findings = find_gate_triage_findings()
    art_failures = find_art_queue_failures()
    unrecorded_art = find_unrecorded_art_items()
    art_choices = find_art_choice_items()

    if review_branches or reviewable_prs:
        role = 'reviewer'
        parts = []
        if review_branches:
            parts.append(f'{len(review_branches)} open worker/* branch(es)')
        if reviewable_prs:
            parts.append(f'{len(reviewable_prs)} green non-worker/* PR(s)')
        reason = ' and '.join(parts) + ' awaiting review'
    elif failing_workflows:
        role = 'workflow-medic'
        # Per-workflow thresholds (conductor/t-104) mean the flagging bar isn't
        # always the same number, so describe each flagged workflow with its
        # own threshold rather than implying one flat number for all of them.
        names = ', '.join(
            sorted(
                f'{f["workflow"]} ({f["consecutive_failures"]}/{f.get("fail_threshold", workflow_fail_threshold)}+)'
                for f in failing_workflows
            )
        )
        reason = f'{len(failing_workflows)} scheduled workflow(s) failing enough runs in a row: {names}'
    elif red_prs:
        role = 'pr-medic'
        by_repo = ', '.join(sorted({pr['repo'] for pr in red_prs}))
        reason = f'{len(red_prs)} open PR(s) with red, stale CI nobody is actively fixing ({by_repo})'
    elif art_failures:
        # Silas, 2026-10-07: Conductor agents should work on fixing failed
        # ArtJob queues. Below CI/PR repair (those block every merge), above
        # everything else: each art run re-fails the same rows, and a rejected
        # prompt never heals by waiting.
        role = 'art-medic'
        kinds: dict[str, int] = {}
        for failure in art_failures:
            kinds[failure.get('kind', '?')] = kinds.get(failure.get('kind', '?'), 0) + 1
        summary = ', '.join(f'{count} {kind}' for kind, count in sorted(kinds.items()))
        reason = f'{len(art_failures)} failed art queue item(s) need fixing ({summary}); see ops/art-queue-health.yaml'
    elif unrecorded_art:
        # Rendered-but-unrecorded art (2026-11-11 PT). Same tier as a failed queue: every
        # day it waits, a render nobody linked drifts further from the task that wanted it.
        role = 'art-medic'
        reason = (
            f'{len(unrecorded_art)} unrecorded-art item(s): {unrecorded_art[0]}; '
            'see ops/unrecorded-art.yaml and docs/agents/roles/art-medic.md "Unrecorded art"'
        )
    elif art_choices:
        # Renders Silas chose in Art Slots that their game still does not show (2026-12-04 PT).
        # Same tier as the other art sweeps: a choice nobody delivers is a click that did nothing.
        role = 'art-medic'
        reason = (
            f'{len(art_choices)} art-choice item(s): {art_choices[0]}; '
            'see ops/art-choices.yaml and docs/agents/roles/art-medic.md "Chosen renders"'
        )
    elif stranded:
        role = 'branch-medic'
        by_repo = ', '.join(sorted({b['repo'] for b in stranded}))
        reason = f'{len(stranded)} stranded branch(es) with unmerged work older than {branch_stale_hours}h ({by_repo})'
    elif semantic_intent.get('due') or semantic_intent.get('upcoming'):
        role = 'roadmap-intent-auditor'
        last = semantic_intent.get('last_report') or 'no prior completed review'
        when = 'overdue' if semantic_intent.get('due') else 'due within one day'
        reason = (
            f'semantic portfolio intent review {when}; latest: {last}. '
            'Read projects/conductor/OVERSIGHT-AGENT.md and perform the real review.'
        )
    elif due_daily:
        role = 'daily-creative'
        task = due_daily[0]
        reason = (
            f'daily creative commitment due: {task.get("project")}/{task.get("task_id")} '
            f'(last checked {task.get("last_checked") or "never"}; '
            f'last completed {task.get("last_completed") or "never"})'
        )
    elif audit['overdue']:
        role = 'site-auditor'
        if audit['last_report'] is None:
            reason = 'weekly site audit has never run'
        else:
            reason = f'weekly site audit overdue ({audit["days_since"]} days since {audit["last_report"]})'
    elif gate_findings:
        # Above worker on purpose: every finding either releases real work back
        # into the queue or stops a gate from sitting on Silas's list for nothing.
        # Each one is cleared in minutes (reclassify, execute, or stamp
        # gate_rechecked after a real re-check), so this cannot starve the queue.
        role = 'gate-triage'
        names = ', '.join(f'{g["project"]}/{g["task_id"]}' for g in gate_findings[:5])
        more = f' (+{len(gate_findings) - 5} more)' if len(gate_findings) > 5 else ''
        reason = f'{len(gate_findings)} needs-human gate(s) look like agent work: {names}{more}'
    elif ready_task:
        role = 'worker'
        reason = f'ready task available: {ready_task.get("project")}/{ready_task.get("task_id")}'
    elif stale_recurring:
        # conductor/t-118: lowest-priority, soft-signal fallback -- only wins
        # when nothing above it (including a genuine ready_task) already has
        # a claim on the session. A stale recurring task is always ALSO
        # pickable as an ordinary ready task (this role never preempts that
        # path); it exists so a continuous-lifecycle project's recurring
        # cadence doesn't silently stay stale forever on a cycle where
        # active-project ready work has fully drained. `stale_recurring_tasks`
        # is still reported below regardless of which role wins, so a caller
        # can see (and choose to act on) staleness even when `worker` won.
        role = 'stale-recurring'
        names = ', '.join(f'{t["project"]}/{t["task_id"]}' for t in stale_recurring)
        reason = f'{len(stale_recurring)} recurring task(s) stale {recurring_stale_days}+ days with no other work claiming this cycle: {names}'
    else:
        role = 'idle'
        reason = (
            'no queued work — this is NOT a stop: walk idle_ladder '
            '(AGENTS.md "Never idle: the fallback ladder") and ship one unit'
        )

    github_token_missing = not github_token
    if github_token_missing:
        github_api_unreachable_detail = 'no GITHUB_TOKEN provided; GitHub-backed signals were never checked'
    elif _unreachable_urls:
        github_api_unreachable_detail = f'{len(_unreachable_urls)} GitHub API call(s) failed (see stderr for URLs)'
    else:
        github_api_unreachable_detail = None
    github_api_unreachable = github_token_missing or bool(_unreachable_urls)

    # conductor/t-115: `worker` and `idle` are the only two roles reachable
    # WITHOUT a GitHub-backed signal actually firing (ready_task comes from
    # the roadmap, not from GitHub) — every role above them in the decision
    # order already required a real GitHub-backed finding to win, so those
    # stay trustworthy regardless of API reachability. But `worker`/`idle`
    # are reached just as easily when reviewer/workflow-medic/pr-medic/
    # branch-medic all came back empty *because the API itself was
    # unreachable*, not because there's genuinely nothing to review/fix/
    # triage. Silently keeping `worker`/`idle` in that case caused a real
    # miss (root TALKBACK.md, 2026-08-13 ~05:15 UTC): this function returned
    # `role: worker` while every api.github.com call 403'd, and three
    # fully-green open PRs sat unreviewed until a session checked the GitHub
    # MCP connector by hand. Downgrade to `reviewer-uncertain` instead of a
    # bare recommendation whenever that gap is live, so a caller reading only
    # `role` (not the `github_api_unreachable` caveat field) still gets
    # steered to check GitHub directly before starting worker/idle work.
    # `stale-recurring` (conductor/t-118) is roadmap-only too, same as
    # worker/idle -- it needs the same downgrade for the same reason.
    underlying_role = role
    underlying_reason = reason
    if role in ('art-medic', 'daily-creative', 'gate-triage', 'worker', 'idle', 'stale-recurring') and github_api_unreachable:
        role = 'reviewer-uncertain'
        reason = (
            f'GitHub API was unreachable ({github_api_unreachable_detail}) — the '
            f'reviewer/workflow-medic/pr-medic/branch-medic checks above could not '
            f'verify PR/branch state, so the underlying "{underlying_role}" '
            f'recommendation ({underlying_reason}) is unverified. Check the GitHub '
            f'MCP connector (or another working transport) for open/reviewable PRs '
            f'directly before falling back to {underlying_role}.'
        )

    return {
        'role': role,
        'reason': reason,
        'playbook': assigned_playbook(role, ready_task),
        'underlying_role': underlying_role,
        'underlying_reason': underlying_reason,
        'repos_checked': repos,
        'candidate_worker_branch_count': len(review_branches),
        'candidate_worker_branches': review_branches,
        'pending_worker_pr_count': len(pending_worker_prs),
        'pending_worker_prs': pending_worker_prs,
        'pending_worker_pr_lookup': pending_worker_pr_lookup,
        'candidate_reviewable_pr_count': len(reviewable_prs),
        'candidate_reviewable_prs': reviewable_prs,
        'failing_scheduled_workflow_count': len(failing_workflows),
        'failing_scheduled_workflows': failing_workflows,
        'red_stale_pr_count': len(red_prs),
        'red_stale_prs': red_prs,
        'art_queue_failure_count': len(art_failures),
        'art_queue_failures': art_failures,
        'unrecorded_art': unrecorded_art,
        'art_choices': art_choices,
        'stranded_branch_count': len(stranded),
        'stranded_branches': stranded,
        'semantic_intent_review_due': bool(semantic_intent.get('due')),
        'semantic_intent_review_upcoming': bool(semantic_intent.get('upcoming')),
        'semantic_intent_review_last_report': semantic_intent.get('last_report'),
        'site_audit_overdue': audit['overdue'],
        'site_audit_last_report': audit['last_report'],
        'site_audit_days_since': audit['days_since'],
        'due_daily_commitment_count': len(due_daily),
        'due_daily_commitments': due_daily,
        'ready_task': ready_task,
        'ready_tasks': queue.get('ready_tasks', []),
        'idle_ladder': IDLE_LADDER if underlying_role == 'idle' else [],
        'projects_with_ready_tasks': queue.get('projects_with_ready_tasks', []),
        'projects_needing_human': queue.get('projects_needing_human', []),
        'gate_triage_finding_count': len(gate_findings),
        'gate_triage_findings': gate_findings,
        'stale_recurring_task_count': len(stale_recurring),
        'stale_recurring_tasks': stale_recurring,
        'github_api_unreachable': github_api_unreachable,
        'github_api_unreachable_detail': github_api_unreachable_detail,
    }


# Per-role step lists live outside AGENTS.md so a session loads only its own
# (token essentialization, 2026-09-30). `idle` walks AGENTS.md's fallback
# ladder, which stays in the core file and is emitted as `idle_ladder`.
ROLE_PLAYBOOKS = {
    'worker': 'docs/agents/roles/worker.md',
    'daily-creative': 'docs/agents/roles/daily-creative.md',
    'stale-recurring': 'docs/agents/roles/worker.md',
    'reviewer': 'docs/agents/roles/reviewer.md',
    'reviewer-uncertain': 'docs/agents/roles/reviewer.md',
    'workflow-medic': 'docs/agents/roles/workflow-medic.md',
    'pr-medic': 'docs/agents/roles/pr-medic.md',
    'art-medic': 'docs/agents/roles/art-medic.md',
    'branch-medic': 'docs/agents/roles/branch-medic.md',
    'site-auditor': 'docs/agents/roles/site-auditor.md',
    'roadmap-intent-auditor': 'projects/conductor/OVERSIGHT-AGENT.md',
    'gate-triage': 'docs/agents/roles/gate-triage.md',
    'idle': None,
}


SPECIALIST_PLAYBOOKS = {
    name: f'docs/agents/roles/{name}.md'
    for name in ('developer', 'content', 'art', 'qa', 'daily-creative')
}


def assigned_playbook(role: str, ready_task: dict | None = None) -> str | None:
    # Keep the established role names for downstream callers and preserve
    # exception routing. Only the ordinary worker's reading assignment changes.
    if role == 'worker' and ready_task:
        return SPECIALIST_PLAYBOOKS.get(ready_task.get('role_hint')) or ROLE_PLAYBOOKS[role]
    return ROLE_PLAYBOOKS.get(role)


def main() -> None:
    import os

    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true', help='accepted for interface parity; this script never writes')
    parser.add_argument(
        '--repos',
        default=','.join(DEFAULT_REPOS),
        help='comma-separated owner/repo list to check for red/stale PRs and stranded branches',
    )
    parser.add_argument('--pr-stale-hours', type=float, default=DEFAULT_PR_STALE_HOURS)
    parser.add_argument('--branch-stale-hours', type=float, default=DEFAULT_BRANCH_STALE_HOURS)
    parser.add_argument('--audit-stale-days', type=float, default=DEFAULT_AUDIT_STALE_DAYS)
    parser.add_argument('--pr-grace-minutes', type=float, default=DEFAULT_PR_GRACE_MINUTES)
    parser.add_argument(
        '--watched-workflows',
        default=','.join(DEFAULT_WATCHED_WORKFLOWS),
        help='comma-separated workflow filenames (in LOCAL_REPO) to check for a failing streak',
    )
    parser.add_argument('--workflow-fail-threshold', type=int, default=DEFAULT_WORKFLOW_FAIL_THRESHOLD)
    parser.add_argument(
        '--workflow-fail-thresholds',
        default=','.join(f'{name}:{count}' for name, count in DEFAULT_WORKFLOW_FAIL_THRESHOLDS.items()),
        help=(
            "comma-separated per-workflow overrides as 'filename:count' -- a watched "
            "workflow not listed here uses --workflow-fail-threshold instead"
        ),
    )
    parser.add_argument(
        '--recurring-stale-days',
        type=float,
        default=DEFAULT_RECURRING_STALE_DAYS,
        help='flag a recurring: true task as stale-recurring once this many days pass with no RAN/NO-OP note marker or updated: bump',
    )
    parser.add_argument(
        '--full',
        action='store_true',
        help='print every field, including empty lists, zero counts and the whole ready queue',
    )
    args = parser.parse_args()


    workflow_fail_thresholds: dict[str, int] = {}
    for entry in args.workflow_fail_thresholds.split(','):
        entry = entry.strip()
        if not entry:
            continue
        name, _, count = entry.partition(':')
        name = name.strip()
        if name and count.strip().lstrip('-').isdigit():
            workflow_fail_thresholds[name] = int(count.strip())

    result = select_role(
        repos=[r.strip() for r in args.repos.split(',') if r.strip()],
        github_token=os.environ.get('GITHUB_TOKEN', '').strip(),
        pr_stale_hours=args.pr_stale_hours,
        branch_stale_hours=args.branch_stale_hours,
        audit_stale_days=args.audit_stale_days,
        pr_grace_minutes=args.pr_grace_minutes,
        watched_workflows=tuple(w.strip() for w in args.watched_workflows.split(',') if w.strip()),
        workflow_fail_threshold=args.workflow_fail_threshold,
        workflow_fail_thresholds=workflow_fail_thresholds,
        recurring_stale_days=args.recurring_stale_days,
    )
    if args.full:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps(compact_result(result), separators=(',', ':')))


COMPACT_READY_TASKS = 5


def _drop_empty(value):
    if isinstance(value, dict):
        return {
            key: _drop_empty(item)
            for key, item in value.items()
            if not (item is None or item is False or item in ([], {}, ''))
        }
    if isinstance(value, list):
        return [_drop_empty(item) for item in value]
    return value


def compact_result(result: dict) -> dict:
    """Session-facing view of select_role(): same signals, fewer tokens.

    Drops null/empty/false fields and zero counts (their lists are empty too),
    repeats of role/reason, the default roadmap path and queue entries past the
    first few. `--full` prints the unabridged result.
    """
    out = copy.deepcopy(result)
    if out.get('underlying_role') == out.get('role'):
        out.pop('underlying_role', None)
        if out.get('underlying_reason') == out.get('reason'):
            out.pop('underlying_reason', None)
    for key in [k for k, v in out.items() if k.endswith('_count') and v == 0]:
        out.pop(key)
    for key in ('ready_task', 'ready_tasks'):
        tasks = out.get(key)
        items = tasks if isinstance(tasks, list) else [tasks] if isinstance(tasks, dict) else []
        for task in items:
            if task.get('roadmap_path') == f"projects/{task.get('project')}/roadmap.yaml":
                task.pop('roadmap_path')
    ready = out.get('ready_tasks') or []
    if ready and ready[0] == out.get('ready_task'):
        ready = ready[1:]
    if len(ready) > COMPACT_READY_TASKS:
        out['more_ready_tasks'] = len(ready) - COMPACT_READY_TASKS
        ready = ready[:COMPACT_READY_TASKS]
    out['ready_tasks'] = ready
    return _drop_empty(out)


if __name__ == '__main__':
    main()
