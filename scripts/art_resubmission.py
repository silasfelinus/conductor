#!/usr/bin/env python3
"""Flag art-ledger cells that would re-render an asset another round already rendered.

WHY THIS EXISTS (conductor/t-215). Deepheart's anthro repaint (conductor#7511) deliberately
re-rendered 94 assets whose earlier 168 ArtJobs were already DONE, and the Worker had to explain
in PR comments that the re-render was intended. Nothing in the ledger said so, so neither a
reviewer nor an art sweep could tell a deliberate new direction from a duplicate submission.

A ledger now declares the deliberate case itself::

    round: deepheart-anthro-cast-and-romances-2026-11-16
    supersedes_round: deepheart-cast-2026-10-30        # or a list of round names

An unsubmitted cell (no job id yet) whose ``asset:`` already has a DONE render in a *different*
ledger round is reported as a duplicate submission unless that earlier round is named in the
ledger's ``supersedes_round``. Cells that already carry a job id are history and never flagged;
subjects without ``asset:`` cannot be compared and are skipped. A marker that names a round no
ledger in the project defines is itself reported, so a typo cannot silently wave a resubmission
through.

    python scripts/art_resubmission.py projects/deepheart/art/ANTHRO-REPAINT-2026-11-16.yaml
    python scripts/art_resubmission.py --all       # every ledger with pending cells

PR CI runs this for changed ledgers through check_changed_art_contract.py. Exit 1 on findings.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATTERNS = ("projects/*/art/*.yaml", "projects/*/art/**/*.yaml")
DONE = "DONE"


def _load(path: Path):
    try:
        return yaml.load(path.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    except (OSError, yaml.YAMLError):
        return None


def is_ledger(data) -> bool:
    return isinstance(data, dict) and isinstance(data.get("lanes"), list) and isinstance(data.get("subjects"), list)


def round_name(ledger, path: Path) -> str:
    """A ledger's round; the file stem stands in when a ledger has no ``round:``."""
    value = ledger.get("round")
    return str(value).strip() if value else path.stem


def superseded_rounds(ledger) -> set[str]:
    value = ledger.get("supersedes_round")
    if not value:
        return set()
    values = value if isinstance(value, list) else [value]
    return {str(v).strip() for v in values if str(v).strip()}


def _lane_keys(ledger) -> list[str]:
    return [lane["key"] for lane in ledger.get("lanes") or [] if isinstance(lane, dict) and lane.get("key")]


def _cells(ledger):
    """(subject, lane_key) pairs, honouring a subject's own ``lane:`` like enqueue_art_requests."""
    lanes = _lane_keys(ledger)
    for subject in ledger.get("subjects") or []:
        if not isinstance(subject, dict):
            continue
        own = [subject["lane"]] if subject.get("lane") else lanes
        for lane in own:
            if lane in lanes:
                yield subject, lane


def _asset(subject) -> str:
    return str(subject.get("asset") or "").strip().strip("/")


def _is_done(subject, lane: str) -> bool:
    if not (subject.get("jobs") or {}).get(lane):
        return False
    art = (subject.get("art") or {}).get(lane)
    return isinstance(art, dict) and str(art.get("status") or "").upper() == DONE


def project_of(path: Path) -> str:
    parts = path.resolve().relative_to(ROOT).parts if path.resolve().is_relative_to(ROOT) else path.parts
    return parts[1] if len(parts) > 1 and parts[0] == "projects" else ""


def rendered_index(root: Path | None = None, ledgers=None) -> tuple[dict, dict]:
    """Return ({(project, asset): {round, ...}}, {project: {round, ...}}) for DONE renders.

    ``ledgers`` may be passed as [(path, data)] (tests); otherwise every ledger under ``root``.
    """
    if ledgers is None:
        root = root or ROOT
        seen = set()
        ledgers = []
        for pattern in LEDGER_PATTERNS:
            for path in sorted(root.glob(pattern)):
                if path in seen:
                    continue
                seen.add(path)
                data = _load(path)
                if is_ledger(data):
                    ledgers.append((path, data))
    rendered: dict = {}
    rounds: dict = {}
    for path, data in ledgers:
        project = str(data.get("project_slug") or project_of(path))
        name = round_name(data, path)
        rounds.setdefault(project, set()).add(name)
        for subject, lane in _cells(data):
            asset = _asset(subject)
            if asset and _is_done(subject, lane):
                rendered.setdefault((project, asset), set()).add(name)
    return rendered, rounds


def resubmission_problems(ledger, path: Path, rendered: dict, rounds: dict) -> list[str]:
    """Findings for one ledger: unmarked re-renders and markers naming unknown rounds."""
    project = str(ledger.get("project_slug") or project_of(path))
    own = round_name(ledger, path)
    allowed = superseded_rounds(ledger)
    problems = []
    known = rounds.get(project, set())
    for name in sorted(allowed - known):
        problems.append(f"supersedes_round names unknown round {name!r} in project {project!r}")
    flagged = set()
    for subject, lane in _cells(ledger):
        if (subject.get("jobs") or {}).get(lane):
            continue
        asset = _asset(subject)
        if not asset:
            continue
        prior = rendered.get((project, asset), set()) - {own} - allowed
        if prior and (subject.get("key"), lane) not in flagged:
            flagged.add((subject.get("key"), lane))
            problems.append(
                f"{subject.get('key')} [{lane}]: asset {asset!r} already rendered by round(s) "
                f"{', '.join(sorted(prior))}; add supersedes_round to re-render deliberately"
            )
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ledgers", nargs="*", help="ledger paths to check")
    parser.add_argument("--all", action="store_true", help="check every ledger in the repo")
    args = parser.parse_args(argv)
    rendered, rounds = rendered_index()
    if args.all:
        paths = sorted({p for pattern in LEDGER_PATTERNS for p in ROOT.glob(pattern)})
    else:
        paths = [Path(p) if Path(p).is_absolute() else ROOT / p for p in args.ledgers]
    total = 0
    for path in paths:
        data = _load(path)
        if not is_ledger(data):
            continue
        for problem in resubmission_problems(data, path, rendered, rounds):
            total += 1
            rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
            print(f"{rel}: {problem}")
    print(f"art resubmission check: {len(paths)} ledger(s), {total} finding(s)")
    return int(bool(total))


if __name__ == "__main__":
    sys.exit(main())
