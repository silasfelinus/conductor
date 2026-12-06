#!/usr/bin/env python3
"""Fail a PR that silently rolls a roadmap task's status backward (conductor/t-217).

A worker branch cut before task-events moved a task forward (conductor#7589/#7590:
t-211 went to ``review`` on main while the branch still said ``claimed``) can, when
the branch rewrites the roadmap block, put the task back to its older status and drop
the note main accumulated since. YAML validation passes that silently.

This check compares every task in each changed ``projects/*/roadmap.yaml`` between the
base ref (origin/main) and the checked-out tree (the PR merge result in CI) and fails
on a backward lifecycle transition -- e.g. review -> claimed, done -> ready -- unless
the PR explains it: a ``task-events/*.yaml`` file for that project/task, or note text
that main does not already have. The stale-branch signature is a rolled-back status whose
note is main's note or an older piece of it; a deliberate close-out (partial work returned
to ready, an intent-audit release) always writes new note text, so it passes.

Usage: python scripts/check_roadmap_status_rollback.py --base origin/main
In PR CI pass ``--base HEAD^1``: the first parent of the checked-out merge commit is
the exact base the merge was computed against, so later main pushes cannot race it.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

# Forward order of the main lifecycle (ready -> claimed -> review -> done). Side
# exits (blocked, needs-human, challenged) are unranked: moving into or out of them
# is a legitimate gate change, except leaving a terminal status.
RANK = {"waiting": 0, "ready": 0, "claimed": 1, "review": 2, "done": 3, "cancelled": 3}
TERMINAL = {"done", "cancelled"}


def git(*args: str, root: Path = ROOT) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True)


def is_rollback(before: str, after: str) -> bool:
    if before == after:
        return False
    if before in TERMINAL:
        return after not in TERMINAL
    if before in RANK and after in RANK:
        return RANK[after] < RANK[before]
    return False


def tasks_by_id(document) -> dict[str, dict]:
    if not isinstance(document, dict):
        return {}
    result = {}
    for task in document.get("tasks") or []:
        if isinstance(task, dict) and task.get("id"):
            result[str(task["id"])] = task
    return result


def note_text(task: dict) -> str:
    return " ".join(str(task.get("note") or "").split())


def find_rollbacks(project: str, base_doc, head_doc, explained: set[tuple[str, str]]) -> list[str]:
    findings = []
    head_tasks = tasks_by_id(head_doc)
    for task_id, base_task in tasks_by_id(base_doc).items():
        head_task = head_tasks.get(task_id)
        if head_task is None:
            continue
        before = str(base_task.get("status") or "")
        after = str(head_task.get("status") or "")
        if not is_rollback(before, after) or (project, task_id) in explained:
            continue
        base_note, head_note = note_text(base_task), note_text(head_task)
        if head_note not in base_note:
            continue  # deliberate edit: the PR wrote new note text explaining the move
        message = f"{project}/{task_id}: status {before} -> {after} on this PR versus base"
        if head_note != base_note:
            message += "; main's newer note text is also dropped (stale copy)"
        findings.append(message)
    return findings


def explained_tasks(event_docs) -> set[tuple[str, str]]:
    explained = set()
    for document in event_docs:
        if isinstance(document, dict) and document.get("project") and document.get("task"):
            explained.add((str(document["project"]), str(document["task"])))
    return explained


def changed_paths(base: str, root: Path = ROOT) -> list[str]:
    output = git("diff", "--name-only", "--diff-filter=AM", base, "--", "projects", "task-events", root=root)
    return [line for line in output.splitlines() if line]


def load_base(base: str, path: str, root: Path = ROOT):
    try:
        return yaml.safe_load(git("show", f"{base}:{path}", root=root))
    except subprocess.CalledProcessError:
        return None  # new roadmap: nothing to roll back


def run(base: str, root: Path = ROOT) -> list[str]:
    paths = changed_paths(base, root)
    event_docs = []
    for path in paths:
        if path.startswith("task-events/") and path.endswith(".yaml"):
            try:
                event_docs.append(yaml.safe_load((root / path).read_text(encoding="utf-8")))
            except (OSError, yaml.YAMLError):
                continue  # validate_task_events.py reports malformed events
    explained = explained_tasks(event_docs)
    findings = []
    for path in paths:
        parts = path.split("/")
        if len(parts) != 3 or parts[0] != "projects" or parts[2] != "roadmap.yaml":
            continue
        base_doc = load_base(base, path, root)
        if base_doc is None:
            continue
        head_doc = yaml.safe_load((root / path).read_text(encoding="utf-8"))
        findings.extend(find_rollbacks(parts[1], base_doc, head_doc, explained))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args(argv)
    findings = run(args.base)
    if not findings:
        print("OK: no unexplained roadmap task status rollbacks versus", args.base)
        return 0
    for finding in findings:
        print(f"ERROR: {finding}", file=sys.stderr)
    print(
        "This PR would move task(s) backward in the lifecycle. Rebase the roadmap edit onto "
        "current main (keep main's status and note), or explain an intentional transition "
        "by adding the reason to the task note or with a task-events/*.yaml event.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
