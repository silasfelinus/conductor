#!/usr/bin/env python3
"""record_animation_release.py -- record a shipped Screen FX build in one step.

animation-manager/t-022: advancing animation-manager/t-007's
``daily_last_completed`` and adding the matching ``builds`` entry to
``projects/animation-manager/PITCHES.yaml`` used to be two separate manual
edits, and they drifted apart across cycles at least once (Frost Window
Etching, 2026-09-23). ``tests/test_animation_daily_release_ledger.py`` catches
the symptom. This script removes the cause: one command writes both files, so
they land in the same commit.

Run it only after the kind_robots PR has merged and the effect is registered in
``stores/animationCatalog.ts`` (the t-007 definition of "shipped"). For an
honest no-op day, advance only ``daily_last_checked`` by hand; do not use this
script.

Usage:
    python scripts/record_animation_release.py <pitch-id> \\
        --component components/screenfx/<pitch-id>.vue \\
        --pr silasfelinus/kind_robots#1234 --merge-sha abc1234 \\
        --released-at 2026-12-12T14:00:00Z \\
        --verification "headless Chromium harness render ..." \\
        [--verification "..."] [--date YYYY-MM-DD] \\
        [--title "New Pitch" --surprise "..."]   # only when the pitch is new
        [--dry-run]

The Pacific date for ``daily_last_checked``/``daily_last_completed`` defaults to
the Pacific calendar date of ``--released-at``. Edits are textual so the rest of
each file keeps its formatting; both files are re-parsed and checked against the
release-ledger invariant before anything is written.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

ROOT = Path(__file__).resolve().parents[1]
PROJECT_DIR = ROOT / 'projects' / 'animation-manager'
TASK_ID = 't-007'
PACIFIC = ZoneInfo('America/Los_Angeles')

PITCH_START = re.compile(r'^  - id:\s*(\S+)\s*$')


class ReleaseError(Exception):
    pass


def _q(value: str) -> str:
    """Single-quoted YAML scalar."""
    return "'" + str(value).replace("'", "''") + "'"


def _dq(value: str) -> str:
    """Double-quoted YAML scalar (JSON strings are valid YAML)."""
    return json.dumps(str(value), ensure_ascii=False)


def parse_released_at(raw: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(raw.replace('Z', '+00:00'))
    except ValueError as exc:
        raise ReleaseError(f'--released-at is not ISO-8601: {raw!r}') from exc
    if parsed.tzinfo is None:
        raise ReleaseError('--released-at needs a timezone, e.g. 2026-12-12T14:00:00Z')
    return parsed


def _block_end(lines: list[str], start: int) -> int:
    """End (exclusive) of a top-level list item starting at ``start``."""
    end = start + 1
    while end < len(lines):
        line = lines[end]
        if line.strip() and (line.startswith('  - ') or not line.startswith('  ')):
            break
        end += 1
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    return end


def _find_item(lines: list[str], item_id: str) -> int | None:
    for idx, line in enumerate(lines):
        match = PITCH_START.match(line)
        if match and match.group(1).strip('\'"') == item_id:
            return idx
    return None


def add_build(
    text: str,
    pitch_id: str,
    *,
    component: str,
    pull_request: str,
    merge_sha: str,
    released_at: str,
    verification: list[str],
    title: str | None = None,
    surprise: str | None = None,
) -> str:
    data = yaml.safe_load(text) or {}
    pitches = [p for p in data.get('pitches') or [] if isinstance(p, dict)]
    existing = next((p for p in pitches if p.get('id') == pitch_id), None)
    for pitch in pitches:
        for build in pitch.get('builds') or []:
            if isinstance(build, dict) and build.get('pull_request') == pull_request:
                raise ReleaseError(
                    f'{pull_request} is already recorded on pitch {pitch.get("id")}'
                )

    lines = text.splitlines()
    trailing_newline = text.endswith('\n')

    if existing is None:
        if not (title and surprise):
            raise ReleaseError(
                f'pitch {pitch_id!r} is not in PITCHES.yaml; pass --title and --surprise '
                'to append it with this build'
            )
        priority = max((p.get('priority') or 0 for p in pitches if isinstance(p.get('priority'), int)), default=0) + 1
        start = None
        for idx in range(len(lines) - 1, -1, -1):
            if PITCH_START.match(lines[idx]):
                start = idx
                break
        if start is None:
            raise ReleaseError('PITCHES.yaml has no pitches list to append to')
        insert_at = _block_end(lines, start)
        version = 1
        new_lines = [
            f'  - id: {pitch_id}',
            f'    title: {_dq(title)}',
            '    status: shipped',
            f'    priority: {priority}',
            f'    surprise: {_dq(surprise)}',
            '    builds:',
        ]
    else:
        start = _find_item(lines, pitch_id)
        if start is None:
            raise ReleaseError(f'could not locate pitch {pitch_id!r} text block')
        end = _block_end(lines, start)
        version = 1 + max(
            (b.get('version') or 0 for b in existing.get('builds') or []
             if isinstance(b, dict) and isinstance(b.get('version'), int)),
            default=0,
        )
        # Pitch-level status -> shipped.
        for idx in range(start + 1, end):
            if re.match(r'^    status:', lines[idx]):
                lines[idx] = '    status: shipped'
                break
        builds_idx = next(
            (idx for idx in range(start + 1, end) if re.match(r'^    builds:\s*(\[\]\s*)?$', lines[idx])),
            None,
        )
        if builds_idx is None:
            insert_at = end
            new_lines = ['    builds:']
        else:
            lines[builds_idx] = '    builds:'
            insert_at = builds_idx + 1
            while insert_at < end and (
                not lines[insert_at].strip() or lines[insert_at].startswith('      ')
            ):
                insert_at += 1
            while insert_at > builds_idx + 1 and not lines[insert_at - 1].strip():
                insert_at -= 1
            new_lines = []

    new_lines += [
        f'      - version: {version}',
        '        status: shipped',
        f'        component: {component}',
        f'        pull_request: {pull_request}',
        f'        merge_sha: {_q(merge_sha)}',
        f'        released_at: {_q(released_at)}',
    ]
    if verification:
        new_lines.append('        verification:')
        new_lines += [f'          - {_dq(item)}' for item in verification]

    lines[insert_at:insert_at] = new_lines
    return '\n'.join(lines) + ('\n' if trailing_newline else '')


def set_daily_dates(text: str, day: date, task_id: str = TASK_ID) -> str:
    lines = text.splitlines()
    trailing_newline = text.endswith('\n')
    start = _find_item(lines, task_id)
    if start is None:
        raise ReleaseError(f'{task_id} not found in roadmap.yaml')
    end = _block_end(lines, start)
    stamp = _q(day.isoformat())
    for key in ('daily_last_checked', 'daily_last_completed'):
        idx = next(
            (i for i in range(start + 1, end) if re.match(rf'^    {key}:', lines[i])),
            None,
        )
        if idx is not None:
            lines[idx] = f'    {key}: {stamp}'
            continue
        anchor = next(
            (i for i in range(start + 1, end) if re.match(r'^    daily_', lines[i])),
            start,
        )
        lines.insert(anchor + 1, f'    {key}: {stamp}')
        end += 1
    return '\n'.join(lines) + ('\n' if trailing_newline else '')


def check_ledger(roadmap_text: str, pitches_text: str, task_id: str = TASK_ID) -> None:
    """Same invariant as tests/test_animation_daily_release_ledger.py."""
    roadmap = yaml.safe_load(roadmap_text) or {}
    task = next(
        (t for t in roadmap.get('tasks') or [] if isinstance(t, dict) and t.get('id') == task_id),
        None,
    )
    if task is None:
        raise ReleaseError(f'{task_id} missing after edit')
    completed = date.fromisoformat(str(task['daily_last_completed']))
    releases = []
    for pitch in (yaml.safe_load(pitches_text) or {}).get('pitches') or []:
        if not isinstance(pitch, dict):
            continue
        for build in pitch.get('builds') or []:
            if isinstance(build, dict) and build.get('released_at'):
                releases.append(date.fromisoformat(str(build['released_at'])[:10]))
    if not releases or max(releases) < completed:
        raise ReleaseError('release ledger would lag daily_last_completed; nothing written')


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('pitch_id')
    parser.add_argument('--component', required=True)
    parser.add_argument('--pr', required=True, help='e.g. silasfelinus/kind_robots#1234')
    parser.add_argument('--merge-sha', required=True)
    parser.add_argument('--released-at', required=True)
    parser.add_argument('--verification', action='append', default=[])
    parser.add_argument('--date', help='Pacific date for daily_last_*; default from --released-at')
    parser.add_argument('--title')
    parser.add_argument('--surprise')
    parser.add_argument('--project-dir', type=Path, default=PROJECT_DIR)
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args(argv)

    if not re.fullmatch(r'[\w.-]+/[\w.-]+#\d+', args.pr):
        print(f'error: --pr must look like owner/repo#123, got {args.pr!r}', file=sys.stderr)
        return 2
    try:
        released = parse_released_at(args.released_at)
        day = (
            date.fromisoformat(args.date)
            if args.date
            else released.astimezone(PACIFIC).date()
        )
        released_iso = released.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        # Keep the ledger's UTC date from preceding the Pacific completion date.
        if date.fromisoformat(released_iso[:10]) < day:
            raise ReleaseError(
                f'released_at UTC date {released_iso[:10]} precedes completion date {day}'
            )
        pitches_path = args.project_dir / 'PITCHES.yaml'
        roadmap_path = args.project_dir / 'roadmap.yaml'
        new_pitches = add_build(
            pitches_path.read_text(encoding='utf-8'),
            args.pitch_id,
            component=args.component,
            pull_request=args.pr,
            merge_sha=args.merge_sha,
            released_at=released_iso,
            verification=args.verification,
            title=args.title,
            surprise=args.surprise,
        )
        new_roadmap = set_daily_dates(roadmap_path.read_text(encoding='utf-8'), day)
        check_ledger(new_roadmap, new_pitches)
    except (ReleaseError, OSError, ValueError, KeyError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1

    if args.dry_run:
        print(f'DRY RUN: would record {args.pitch_id} ({args.pr}) released {released_iso}; '
              f'{TASK_ID} daily_last_checked/completed -> {day}')
        return 0
    pitches_path.write_text(new_pitches, encoding='utf-8')
    roadmap_path.write_text(new_roadmap, encoding='utf-8')
    print(f'RECORDED: {args.pitch_id} ({args.pr}) released {released_iso}; '
          f'{TASK_ID} daily_last_checked/completed -> {day}. Commit both files together.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
