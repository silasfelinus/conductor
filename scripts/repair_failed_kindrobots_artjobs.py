#!/usr/bin/env python3
"""Repair and requeue failed Kind Robots ArtJobs with known legacy defects.

The script first lists FAILED jobs through the authenticated queue API, selects
only Kind Robots-targeted jobs whose imagePath is not canonical, whose prompt
contains the retired brand-style token, or whose failure matches one of the
specific pre-2026-08-08 prompt shapes that Kind Robots now knows how to migrate
on requeue. It then sends those exact IDs to the scoped requeue endpoint.
Dry-run by default.

A second, equally narrow class is cancelled rather than requeued: the
2026-12-30/31 forum and film pictures whose stored prompts still carry a
doubled full stop, plus the matching private-forum rows whose sealed error
hid the same validation. Kind Robots #8079 fixed the producers and production
is already on that commit, so requeueing the old payloads would fail again.
Only the listed incident IDs are cancelled, and only while their error still
matches that class, so a later regression stays visible to art-medic.

Failures outside that deliberately narrow repair policy are reported with a
bounded diagnostic (id, engine, and error only). This keeps scheduled repair
runs useful for incident diagnosis without dumping prompts or silently implying
that an unselected failure was not seen.
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consume_art_queue as consumer  # noqa: E402

KIND_ROBOTS_REPO = "silasfelinus/kind_robots"
PAGE_SIZE = 200
REQUEUE_BATCH_SIZE = 100
DIAGNOSTIC_ERROR_LIMIT = 1000
VAGUE_ART_DIRECTION = re.compile(
    r"\b(?:(?:rich|cohesive|friendly)\s+)?Kind\s+Robots\s+"
    r"(?:visual\s+)?(?:style|language)\b",
    re.IGNORECASE,
)
PROMPT_CONTRACT_FAILURE = "Art prompt rejected by the prompt contract"
SEALED_FORUM_VALIDATION = "A private forum picture did not pass validation"
# Incident IDs from ops/art-queue-health.yaml after kind_robots#8079. Cancel
# these stale FAILED rows; do not generalize the class, or a later producer
# regression would disappear from art-medic.
STALE_FORUM_CLAIM_FAILURE_IDS = frozenset(
    {
        85432,
        85433,
        85434,
        85435,
        85437,
        85438,
        85439,
        85440,
        85616,
        85617,
        85619,
        85620,
        85722,
        85723,
        85725,
        85726,
        85762,
        85763,
        85765,
        85766,
    }
)
STALE_FORUM_CANCEL_REASON = (
    "Stale forum/film ArtJob from the 2026-12-30 doubled-stop claim failures; "
    "producer fixed in kind_robots#8079. Later forum turns draw with the repaired prompt path."
)
# FAILED jobs that a later round re-ran stay FAILED in Kind Robots forever. Listing the id
# here (with the job that replaced it) keeps them out of art-queue-health as history.
SUPERSEDED_FILE = Path(__file__).resolve().parent.parent / "ops" / "superseded-art-jobs.yaml"


def superseded_jobs(path=SUPERSEDED_FILE):
    """Map of ArtJob id -> reason for FAILED jobs a later round replaced."""
    import yaml

    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except FileNotFoundError:
        return {}
    return {
        int(row["id"]): str(row.get("reason") or "superseded")
        for row in data.get("superseded") or []
        if isinstance(row, dict) and row.get("id") is not None
    }


def failed_jobs():
    page = 1
    while True:
        status, response = consumer.http_json(
            "GET",
            f"{consumer.KR_BASE_URL}/api/art/queue"
            f"?status=FAILED&page={page}&pageSize={PAGE_SIZE}",
        )
        if status != 200 or not response or not response.get("success"):
            raise RuntimeError(
                f"failed ArtJob listing returned HTTP {status}: "
                f"{response and response.get('message')}"
            )

        data = response.get("data") or {}
        jobs = data.get("jobs") or []
        for job in jobs:
            if isinstance(job, dict):
                yield job

        pagination = data.get("pagination") or {}
        if not pagination.get("hasNextPage"):
            break
        page += 1


def legacy_prompt_contract_reason(job):
    """Recognize only prompt failures backed by the Aug 8 production incident.

    Kind Robots #1606/#1609/#1622 fixed the producers and the claim-time gate.
    The requeue endpoint now migrates these exact historical phrases. This
    classifier merely allows those known fossils to reach that migration; it
    intentionally does not try to rewrite or auto-retry arbitrary contract
    failures.
    """
    error = " ".join(str(job.get("error") or "").split())
    if PROMPT_CONTRACT_FAILURE not in error:
        return None

    if (
        '[format-vocabulary] "card composition"' in error
        and (
            '[format-vocabulary] "treasure card"' in error
            or '[format-vocabulary] "ability card"' in error
        )
    ):
        return "pre-contract card-format prompt"

    if (
        '[conditional-instruction] "only when"' in error
        and '[conditional-instruction] "when the subject"' in error
    ):
        return "pre-contract conditional cast prompt"

    return None


def repair_reasons(job):
    payload = job.get("payload") or {}
    if not isinstance(payload, dict):
        return []
    if str(payload.get("targetRepo") or "").strip() != KIND_ROBOTS_REPO:
        return []

    reasons = []
    image_path = str(payload.get("imagePath") or "").strip().replace("\\", "/")
    prompt = str(
        payload.get("promptString")
        or payload.get("artPrompt")
        or payload.get("prompt")
        or ""
    )

    if image_path and not image_path.lstrip("/").startswith("public/images/"):
        reasons.append(f"legacy imagePath {image_path}")
    if VAGUE_ART_DIRECTION.search(prompt):
        reasons.append("vague Kind Robots style token")

    contract_reason = legacy_prompt_contract_reason(job)
    if contract_reason:
        reasons.append(contract_reason)
    return reasons


def stale_forum_cancel_reason(job):
    """Return a cancel reason for the known 2026-12-30/31 forum claim failures."""
    try:
        job_id = int(job.get("id"))
    except (TypeError, ValueError):
        return None
    if job_id not in STALE_FORUM_CLAIM_FAILURE_IDS:
        return None
    error = " ".join(str(job.get("error") or "").split())
    if error.startswith(SEALED_FORUM_VALIDATION):
        return STALE_FORUM_CANCEL_REASON
    if (
        "ArtJob validation failed before claim" in error
        and "[assembled-copy]" in error
        and "doubled full stop" in error
    ):
        return STALE_FORUM_CANCEL_REASON
    return None


def cancel_failed_jobs(job_ids, reason):
    """Cancel FAILED ArtJobs in page-sized batches. Returns leftover IDs."""
    leftover = []
    cancelled = 0
    for batch in chunks(job_ids, REQUEUE_BATCH_SIZE):
        status, response = consumer.http_json(
            "POST",
            f"{consumer.KR_BASE_URL}/api/art/queue/cancel-failed",
            {"jobIds": batch, "reason": reason},
            timeout=180,
        )
        if status != 200 or not response or not response.get("success"):
            leftover.extend(batch)
            print(
                f"  FAILED cancel batch {batch[0]}..{batch[-1]}: HTTP {status} "
                f"{response and response.get('message')}",
                file=sys.stderr,
            )
            continue
        data = response.get("data") or {}
        cancelled += int(data.get("cancelledCount") or 0)
        skipped = int(data.get("skippedCount") or 0)
        print(
            f"  cancelled {data.get('cancelledCount', 0)} stale FAILED ArtJob(s)"
            + (f"; skipped {skipped}" if skipped else "")
        )
    print(f"Cancelled {cancelled}/{len(job_ids)} stale forum/film ArtJobs.")
    return leftover


def failure_diagnostic(job):
    """Return a prompt-free, bounded diagnostic for an unhandled FAILED row."""
    job_id = job.get("id", "?")
    engine = str(job.get("engine") or "unknown").strip() or "unknown"
    error = " ".join(str(job.get("error") or "(no error text)").split())
    if len(error) > DIAGNOSTIC_ERROR_LIMIT:
        error = error[: DIAGNOSTIC_ERROR_LIMIT - 1] + "…"
    return f"ArtJob {job_id}: engine={engine}; error={error}"


def chunks(values, size):
    for index in range(0, len(values), size):
        yield values[index : index + size]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--live",
        action="store_true",
        help="repair payloads and requeue selected jobs, and cancel listed stale forum failures",
    )
    args = parser.parse_args()

    if args.live and not consumer.KR_API_TOKEN:
        print("KR_API_TOKEN is required for --live.", file=sys.stderr)
        return 1

    selected = []
    cancel_ids = []
    unhandled = []
    superseded = superseded_jobs()
    for job in failed_jobs():
        reasons = repair_reasons(job)
        if not reasons:
            if str(job.get("id")).isdigit() and int(job["id"]) in superseded:
                print(f"  ArtJob {job['id']}: superseded ({superseded[int(job['id'])]})")
                continue
            cancel_reason = stale_forum_cancel_reason(job)
            if cancel_reason:
                cancel_ids.append(int(job["id"]))
                print(f"  ArtJob {job['id']}: cancel ({cancel_reason})")
                continue
            unhandled.append(job)
            continue
        selected.append(int(job["id"]))
        print(f"  ArtJob {job['id']}: {', '.join(reasons)}")

    if unhandled:
        print(f"Unhandled FAILED ArtJobs ({len(unhandled)}):")
        for job in unhandled:
            print(f"  {failure_diagnostic(job)}")

    if not selected and not cancel_ids:
        print("No failed Kind Robots ArtJobs need a known legacy repair.")
        return 0

    if selected:
        print(
            f"{'LIVE' if args.live else 'DRY RUN'}: "
            f"{len(selected)} failed ArtJob(s) selected"
        )
    if cancel_ids:
        print(
            f"{'LIVE' if args.live else 'DRY RUN'}: "
            f"{len(cancel_ids)} stale forum/film ArtJob(s) selected to cancel"
        )
    if not args.live:
        if selected:
            print("Pass --live to repair and requeue these exact IDs.")
        if cancel_ids:
            print("Pass --live to cancel these exact stale IDs.")
        return 0

    failures = []
    if cancel_ids:
        failures.extend(cancel_failed_jobs(cancel_ids, STALE_FORUM_CANCEL_REASON))

    repaired = 0
    for batch in chunks(selected, REQUEUE_BATCH_SIZE):
        status, response = consumer.http_json(
            "POST",
            f"{consumer.KR_BASE_URL}/api/art/queue/reenqueue-failed",
            {"jobIds": batch},
            timeout=180,
        )
        if status != 200 or not response or not response.get("success"):
            failures.extend(batch)
            print(
                f"  FAILED batch {batch[0]}..{batch[-1]}: HTTP {status} "
                f"{response and response.get('message')}",
                file=sys.stderr,
            )
            continue

        data = response.get("data") or {}
        queued = data.get("requeuedJobIds") or []
        repaired += len(queued)
        failures.extend(data.get("failedSourceJobIds") or [])
        print(
            f"  repaired/requeued {len(queued)} job(s); "
            f"paths fixed {data.get('repairedImagePathCount', 0)}, "
            f"prompts fixed {data.get('repairedPromptCount', 0)}"
        )

    if selected:
        print(f"Repaired and requeued {repaired}/{len(selected)} selected ArtJobs.")
    if failures:
        print(f"Failed IDs: {sorted(set(failures))}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
