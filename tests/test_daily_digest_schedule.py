import re
from pathlib import Path

from tests.daily_digest_contract import assert_no_post_email_failure_step, post_email_block


ROOT = Path(__file__).resolve().parent.parent
HOURLY = ROOT / ".github" / "workflows" / "hourly-conductor.yml"
DIGEST = ROOT / ".github" / "workflows" / "daily-digest.yml"
RETRY = ROOT / ".github" / "workflows" / "daily-digest-retry.yml"
TASK_EVENTS = ROOT / ".github" / "workflows" / "process-task-events.yml"
CRON_RE = re.compile(r"cron:\s*[\"']([^\"']+)[\"']")


def cron_schedules(path: Path) -> list[str]:
    return CRON_RE.findall(path.read_text(encoding="utf-8"))


def daily_minutes(cron: str) -> int:
    minute, hour, day, month, weekday = cron.split()
    assert (day, month, weekday) == ("*", "*", "*")
    return int(hour) * 60 + int(minute)


def test_daily_digest_has_one_morning_cycle_and_hourly_is_report_only():
    hourly_text = HOURLY.read_text(encoding="utf-8")
    digest = cron_schedules(DIGEST)

    assert "0 * * * *" in cron_schedules(HOURLY)
    assert "build_conductor_summary_report_only.py" in hourly_text
    assert "build_dream_records.py" not in hourly_text
    assert len(digest) == 1

    minute, hour, *_ = digest[0].split()
    assert int(hour) == 17
    assert int(minute) >= 30


def test_digest_retry_watchdog_keeps_expected_offsets():
    digest = cron_schedules(DIGEST)
    retry = cron_schedules(RETRY)

    assert len(digest) == 1
    assert len(retry) == 2

    primary = daily_minutes(digest[0])
    fallbacks = [daily_minutes(schedule) for schedule in retry]
    assert fallbacks == [primary + 60, primary + 180]


def test_digest_sentinel_recovers_from_non_schedule_conductor_activity():
    workflow = TASK_EVENTS.read_text(encoding="utf-8")
    sentinel = workflow[workflow.index("  daily-digest-sentinel:") :]

    assert "github.event_name == 'schedule'" in sentinel
    assert "github.event_name == 'workflow_dispatch'" in sentinel
    assert "github.event_name == 'push'" in sentinel
    assert "github.event_name == 'pull_request'" not in sentinel
    assert "task-events/*.yaml" in workflow
    # The merged-PR carrier never started after 2026-12-02; pushes suffice.
    assert "pull_request_target:" not in workflow
    assert "scripts/ensure_daily_digest.sh?ref=main" in sentinel
    assert "bash /tmp/ensure_daily_digest.sh" in sentinel


def test_daily_dream_sidecars_annotate_without_manufacturing_a_failed_digest_run():
    workflow = DIGEST.read_text(encoding="utf-8")

    # A missing build is surfaced as an error annotation plus a step-summary line,
    # but delivery continues and no post-email step fails the run.
    assert "::error::Tomorrow's Daily Dream object build failed or produced no bundle" in workflow
    assert "Daily Dream production: FAILED" in workflow
    assert "::warning::Daily Dream live composed-field verification found drift" in workflow
    assert_no_post_email_failure_step(workflow)

    assert "continue-on-error" not in post_email_block(workflow)


def test_delayed_schedule_cannot_resend_after_watchdog_replacement_succeeds():
    workflow = DIGEST.read_text(encoding="utf-8")

    assert "delivery-guard:" in workflow
    assert "Suppress a delayed duplicate delivery" in workflow
    assert "GITHUB_RUN_ID" in workflow
    assert "select(.id < $current)" in workflow
    assert '.actor.login == "github-actions[bot]"' in workflow
    assert 'select(.name == "digest")' in workflow
    assert '.conclusion == "success"' in workflow
    assert 'TZ=America/Los_Angeles date +%F' in workflow
    assert 'fromdateiso8601) >= $since' in workflow
    assert '.name == "Email via Brevo"' in workflow
    assert "needs: delivery-guard" in workflow
    assert "needs.delivery-guard.outputs.should_run == 'true'" in workflow
    assert "Human workflow_dispatch is explicit" in workflow


def test_digest_freezes_email_before_preparing_tomorrows_art():
    workflow = DIGEST.read_text(encoding="utf-8")

    digest_pos = workflow.index("python scripts/build_digest.py")
    email_payload_pos = workflow.index("python scripts/build_digest_email_v2.py")
    build_pos = workflow.index("python scripts/run_daily_dream_build.py --date")
    submit_pos = workflow.index("python scripts/submit_daily_dream_art.py")
    email_pos = workflow.index("- name: Email via Brevo")

    assert digest_pos < email_payload_pos < build_pos < submit_pos < email_pos
    assert "submit_daily_dream_art.py --wait-timeout" not in workflow
    assert "TZ=America/Los_Angeles date +%F" in workflow
    assert 'DAILY_DREAM_SCHEDULED: "1"' in workflow
    assert "continue-on-error: true" in workflow


def test_dead_air_is_on_demand_and_digest_schedule_is_unchanged():
    dead_air = ROOT / ".github" / "workflows" / "dead-air-daily.yml"
    scripts = ROOT / "scripts" / "ensure_daily_digest.sh"
    workflow = dead_air.read_text(encoding="utf-8")
    assert "  workflow_dispatch:" in workflow
    assert "  schedule:" not in workflow
    assert "  push:" not in workflow
    assert daily_minutes(cron_schedules(DIGEST)[0]) == 17 * 60 + 30
    assert 'MIN_UTC_HOUR="${MIN_UTC_HOUR:-18}"' in scripts.read_text()


def test_watchdog_requires_pacific_date_and_actual_email_step():
    script = (ROOT / "scripts" / "ensure_daily_digest.sh").read_text()
    assert 'TZ=America/Los_Angeles date +%F' in script
    assert 'fromdateiso8601) >= $since' in script
    assert '.name == "Email via Brevo" and .conclusion == "success"' in script
    assert "missed >= MAX_ATTEMPTS" in script


def test_journal_schedule_is_read_only_and_legacy_is_explicit():
    workflow = DIGEST.read_text(encoding="utf-8")
    journal = workflow[workflow.index("  journal-progress:"):workflow.index("  delivery-guard:")]
    assert "python scripts/project_progress_history.py" in journal
    assert "project-progress-rolling.json" in journal
    assert "send_digest" not in journal
    assert "KR_API_TOKEN" not in journal
    assert "github.event_name == 'workflow_dispatch' && inputs.legacy_creative_cycle == true" in workflow
    assert "if: ${{ false }} # Historical revision path" in workflow
    assert 'LEGACY_CREATIVE_DIGEST:-false' in (ROOT / "scripts" / "ensure_daily_digest.sh").read_text()


def test_hourly_journal_cache_is_generated_from_fresh_main_before_push():
    workflow = HOURLY.read_text(encoding="utf-8")
    commit = workflow[workflow.index("      - name: Commit conductor report"):]
    assert "python scripts/project_progress_history.py --rolling-only" in commit
    assert commit.index("git fetch origin main") < commit.index("git switch --detach origin/main") < commit.index("python scripts/project_progress_history.py --rolling-only") < commit.index("git push origin HEAD:main")
    assert "git add CONDUCTOR-REPORT.md project-progress-rolling.json" in commit
    assert "send_digest" not in commit
    assert "git rebase origin/main" not in commit
