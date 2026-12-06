#!/usr/bin/env python3
"""
validate_roadmaps.py — confirm every projects/*/roadmap.yaml still parses as a
mapping with a `tasks` list, that no project's tasks reuse an `id`, and that task
statuses / actionable task stakes / effective project kinds use supported enum
values. Used by the process-task-events workflow after a surgical text edit, and by
the pytest suite (tests/test_validate_roadmaps.py) that runs on every PR via
.github/workflows/ci.yml, so this fails CI immediately rather than silently
landing. Safe to run standalone.

A duplicate task id lets tooling that keys on id (claim_task.py, set_task_field.py,
close_task.py -- see scripts/set_task_field.py's find_task_block, which matches the
FIRST occurrence and silently ignores the rest) operate on the wrong task, or make
the second occurrence unreachable entirely. This happened for real twice in
interface-vision's roadmap on 2026-08-02: first t-053/t-054/t-055/t-056 each used
twice, then the manual renumbering fix (to t-058..t-061) collided with pre-existing
t-061/t-062 -- see interface-vision/t-062's note and this repo's TALKBACK.md that
date. audit_roadmaps.py already detects this (DUPLICATE_TASK_ID) but only reports
it advisorily; it never fails CI, so the second collision landed anyway.

An unknown task status is the same failure shape, and it bit the portfolio's
top-priority project (conductor/t-120, 2026-08-20). Every selection path --
next_ready_task.py's first_ready_task, run_worker.py's find_ready_task,
claim_task.py, select_role.py -- matches `status == "ready"` exactly, so a task
parked in a status outside the AGENTS.md lifecycle is not "not yet startable", it
is invisible: it never appears as ready work, never appears as a gate, and never
appears as blocked. Kapowarr sat at the top of projects/priority.yaml with its
entire remaining 8-task backlog written as `status: not-started` (a valid
*milestone* status, never a task one), so every scheduled cycle read the #1
project as having no claimable work and fell through to lower-priority recurring
polish tasks. audit_roadmaps.py had been reporting all 8 as INVALID_STATUS errors
the whole time, advisorily, exactly like DUPLICATE_TASK_ID before it.

A duplicate key inside one mapping is the same shape again. yaml.safe_load keeps
the last value silently, but set_task_field.py refuses to edit a task whose block
carries a field twice (conductor/t-197), so the task-events processor fails on
main and on every open PR until someone deletes the line by hand. Hand-written
claim commits that add `updated:` above an existing one did this twice in fifteen
minutes on 2026-10-20 (interface-vision/t-105, zuzu-shifting-lands/t-033).

Usage: python scripts/validate_roadmaps.py
"""
from __future__ import annotations

import collections
import sys
from pathlib import Path

import yaml

try:
    from project_lifecycle import PROJECT_LIFECYCLE_STATUSES, load_project_overrides
    from playtest_readiness import game_standard_errors, playtest_readiness_errors
    from sync_playtest_master_issues import explicitly_waived_owner_playtest
except ModuleNotFoundError:  # imported as scripts.validate_roadmaps in pytest
    from scripts.project_lifecycle import PROJECT_LIFECYCLE_STATUSES, load_project_overrides
    from scripts.playtest_readiness import game_standard_errors, playtest_readiness_errors
    from scripts.sync_playtest_master_issues import explicitly_waived_owner_playtest

ROOT = Path(__file__).resolve().parents[1]
# The status lifecycle AGENTS.md defines ("Status lifecycle": ready -> claimed ->
# review -> done, side exits blocked / needs-human / challenged / waiting). Kept
# deliberately identical to audit_roadmaps.py's VALID_STATUS, which reports the
# same finding advisorily as INVALID_STATUS; tests/test_validate_roadmaps.py
# asserts the two sets stay in sync so a future lifecycle change can't leave the
# hard CI gate and the advisory report disagreeing.
VALID_TASK_STATUSES = {
    "ready",
    "waiting",
    "blocked",
    "claimed",
    "review",
    "needs-human",
    "done",
    "challenged",
    "cancelled",
}
VALID_TASK_STAKES = {"reversible", "outward-facing", "irreversible"}
VALID_PROJECT_KINDS = {"software", "content", "proposal", "brainstorm", "infrastructure"}


def duplicate_task_ids(tasks: list) -> list[str]:
    ids = [str(task.get("id")) for task in tasks if isinstance(task, dict) and task.get("id")]
    counts = collections.Counter(ids)
    return sorted(task_id for task_id, count in counts.items() if count > 1)


class _DuplicateKeyLoader(yaml.SafeLoader):
    """SafeLoader that records every mapping key seen twice in one mapping."""

    def construct_mapping(self, node, deep=False):
        seen: dict = {}
        for key_node, _value in node.value:
            key = self.construct_object(key_node, deep=deep)
            line = key_node.start_mark.line + 1
            if key in seen:
                self.duplicates.append((str(key), seen[key], line))
            else:
                seen[key] = line
        return super().construct_mapping(node, deep=deep)


def duplicate_mapping_keys(text: str) -> list[tuple[str, int, int]]:
    """(key, first line, repeated line) for each key a mapping in `text` repeats."""
    loader = _DuplicateKeyLoader(text)
    loader.duplicates = []
    try:
        loader.get_single_data()
    finally:
        loader.dispose()
    return loader.duplicates


def main() -> int:
    ok = True
    overrides_path = ROOT / "project-overrides.yaml"
    overrides = load_project_overrides(overrides_path) if overrides_path.exists() else {}
    for slug, cfg in overrides.items():
        status = str(cfg.get("status", "active"))
        if status not in PROJECT_LIFECYCLE_STATUSES:
            print(f"invalid project lifecycle status for {slug}: {status}", file=sys.stderr)
            ok = False
        # Member projects (Silas, 2026-11-01 PT: Daily Dream Workshop micro apps are "a subset
        # of that one project") never compete in the first-tier `active` queue.
        parent = cfg.get("parent")
        if parent:
            parent_cfg = overrides.get(str(parent))
            if parent_cfg is None:
                print(f"project {slug} names unknown parent {parent!r}", file=sys.stderr)
                ok = False
            elif str(parent_cfg.get("status", "active")) not in ("active", "playtest", "continuous"):
                print(f"project {slug}'s parent {parent} is not workable", file=sys.stderr)
                ok = False
            if status == "active":
                print(
                    f"member project {slug} (parent {parent}) cannot be `active`; use continuous or an inactive status",
                    file=sys.stderr,
                )
                ok = False
    for path in sorted((ROOT / "projects").glob("*/roadmap.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("tasks", []), list):
            print(f"invalid roadmap: {path}", file=sys.stderr)
            ok = False
            continue

        slug = str(data.get("project") or path.parent.name)
        override = overrides.get(slug, {})
        lifecycle = str(override.get("status", "active"))
        if overrides and lifecycle == "active":
            open_tasks = [task for task in data["tasks"] if isinstance(task, dict) and task.get("status") not in ("done", "cancelled")]
            if not open_tasks:
                print(
                    f"active project has no open tasks: {slug} -- reconcile its goal, add real work, or explicitly finish/pause it",
                    file=sys.stderr,
                )
                ok = False

        if lifecycle == "playtest":
            readiness_errors = playtest_readiness_errors(data["tasks"])
            if explicitly_waived_owner_playtest(slug, override, data["tasks"], readiness_errors):
                print(f"owner-approved early playtest: {slug}, unfinished original tasks remain", file=sys.stderr)
                readiness_errors = []
            for problem in readiness_errors:
                print(f"playtest readiness failed for {slug}: {problem}", file=sys.stderr)
                ok = False
            # Opt-in evidence gaps hold only this project's handoff; report, don't fail CI.
            for gap in game_standard_errors(data):
                print(f"warning: playtest handoff held for {slug}: {gap}", file=sys.stderr)

        raw_kind = override.get("kind") or data.get("kind")
        if raw_kind is not None and str(raw_kind) not in VALID_PROJECT_KINDS:
            print(
                f"invalid project kind for {slug}: {raw_kind!r} -- expected one of {', '.join(sorted(VALID_PROJECT_KINDS))}",
                file=sys.stderr,
            )
            ok = False

        for key, first, again in duplicate_mapping_keys(path.read_text(encoding="utf-8")):
            print(
                f"duplicate key {key!r} in {path} at lines {first} and {again} "
                "-- YAML keeps the last one silently and set_task_field.py refuses to edit the task; delete one",
                file=sys.stderr,
            )
            ok = False

        dupes = duplicate_task_ids(data["tasks"])
        if dupes:
            print(
                f"duplicate task id(s) in {path}: {', '.join(dupes)} "
                "-- each task id must be unique within a project's roadmap",
                file=sys.stderr,
            )
            ok = False

        for task in data["tasks"]:
            if not isinstance(task, dict) or "status" not in task:
                continue
            status = task.get("status")
            if status not in VALID_TASK_STATUSES:
                print(
                    f"invalid task status in {path} for {str(task.get('id') or '<missing>')}: {status!r} "
                    f"-- expected one of {', '.join(sorted(VALID_TASK_STATUSES))}; a task in any other "
                    "status is invisible to every selection path, not merely not-yet-startable",
                    file=sys.stderr,
                )
                ok = False

        for task in data["tasks"]:
            if not isinstance(task, dict) or task.get("status") == "done" or "stakes" not in task:
                continue
            stakes = task.get("stakes")
            task_id = str(task.get("id") or "<missing>")
            if stakes not in VALID_TASK_STAKES:
                print(
                    f"invalid task stakes in {path} for {task_id}: {stakes!r} -- expected one of {', '.join(sorted(VALID_TASK_STAKES))}",
                    file=sys.stderr,
                )
                ok = False

    if not ok:
        return 1
    print("Roadmaps valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
