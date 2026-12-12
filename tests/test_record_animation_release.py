"""animation-manager/t-022: one step records the release ledger and daily dates."""
from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

import record_animation_release as rar

ROOT = Path(__file__).resolve().parents[1]

PITCHES = """updated: "2026-09-28T17:30:00+00:00"

pitches:
  - id: old-one
    title: Old One
    status: shipped
    priority: 1
    surprise: old
    builds:
      - version: 1
        status: shipped
        component: components/screenfx/old-one.vue
        pull_request: silasfelinus/kind_robots#1
        merge_sha: 'aaa'
        released_at: '2026-12-01T14:00:00Z'
    notes: keep me
  - id: pitched-one
    title: Pitched One
    status: pitched
    priority: 2
    surprise: soon
"""

ROADMAP = """project: animation-manager
tasks:
  - id: t-006
    title: other
    status: ready
  - id: t-007
    title: daily
    status: ready
    recurring: true
    daily_commitment: true
    note: |-
      history
    daily_last_checked: '2026-12-01'
    daily_last_completed: '2026-12-01'
  - id: t-008
    title: after
"""


def _setup(tmp_path: Path) -> Path:
    (tmp_path / 'PITCHES.yaml').write_text(PITCHES, encoding='utf-8')
    (tmp_path / 'roadmap.yaml').write_text(ROADMAP, encoding='utf-8')
    return tmp_path


def _base(tmp_path, *extra):
    return [
        '--project-dir', str(tmp_path),
        '--component', 'components/screenfx/x.vue',
        '--pr', 'silasfelinus/kind_robots#99',
        '--merge-sha', 'abc1234',
        '--released-at', '2026-12-12T14:00:00Z',
        '--verification', "harness render, no 'errors'",
        *extra,
    ]


def test_existing_pitch_gets_build_and_dates_in_one_step(tmp_path):
    _setup(tmp_path)
    assert rar.main(['pitched-one', *_base(tmp_path)]) == 0
    pitches = yaml.safe_load((tmp_path / 'PITCHES.yaml').read_text())
    pitch = next(p for p in pitches['pitches'] if p['id'] == 'pitched-one')
    assert pitch['status'] == 'shipped'
    assert pitch['builds'][0]['version'] == 1
    assert pitch['builds'][0]['released_at'] == '2026-12-12T14:00:00Z'
    assert pitch['builds'][0]['verification'] == ["harness render, no 'errors'"]
    task = next(t for t in yaml.safe_load((tmp_path / 'roadmap.yaml').read_text())['tasks'] if t['id'] == 't-007')
    assert task['daily_last_checked'] == '2026-12-12'
    assert task['daily_last_completed'] == '2026-12-12'
    assert task['note'] == 'history'


def test_second_build_inserted_inside_builds_list(tmp_path):
    _setup(tmp_path)
    assert rar.main(['old-one', *_base(tmp_path)]) == 0
    pitches = yaml.safe_load((tmp_path / 'PITCHES.yaml').read_text())
    pitch = pitches['pitches'][0]
    assert [b['version'] for b in pitch['builds']] == [1, 2]
    assert pitch['notes'] == 'keep me'


def test_new_pitch_requires_title_and_surprise(tmp_path):
    _setup(tmp_path)
    assert rar.main(['brand-new', *_base(tmp_path)]) == 1
    assert (tmp_path / 'PITCHES.yaml').read_text() == PITCHES
    assert rar.main(['brand-new', *_base(tmp_path, '--title', 'Brand: New', '--surprise', 'wow')]) == 0
    pitch = yaml.safe_load((tmp_path / 'PITCHES.yaml').read_text())['pitches'][-1]
    assert pitch['id'] == 'brand-new' and pitch['title'] == 'Brand: New'
    assert pitch['priority'] == 3 and pitch['builds'][0]['pull_request'] == 'silasfelinus/kind_robots#99'


def test_duplicate_pr_and_dry_run_write_nothing(tmp_path):
    _setup(tmp_path)
    assert rar.main(['pitched-one', *_base(tmp_path, '--dry-run')]) == 0
    assert (tmp_path / 'PITCHES.yaml').read_text() == PITCHES
    assert (tmp_path / 'roadmap.yaml').read_text() == ROADMAP
    assert rar.main(['pitched-one', *_base(tmp_path)]) == 0
    before = (tmp_path / 'PITCHES.yaml').read_text()
    assert rar.main(['old-one', *_base(tmp_path)]) == 1
    assert (tmp_path / 'PITCHES.yaml').read_text() == before


def test_pacific_date_default_and_ledger_guard(tmp_path):
    _setup(tmp_path)
    args = _base(tmp_path)
    args[args.index('--released-at') + 1] = '2026-12-12T03:00:00Z'  # Dec 11 PT
    assert rar.main(['pitched-one', *args]) == 0
    task = next(t for t in yaml.safe_load((tmp_path / 'roadmap.yaml').read_text())['tasks'] if t['id'] == 't-007')
    assert task['daily_last_completed'] == '2026-12-11'
    _setup(tmp_path)
    assert rar.main(['pitched-one', *_base(tmp_path, '--date', '2026-12-13')]) == 1
    assert (tmp_path / 'roadmap.yaml').read_text() == ROADMAP


def test_dry_run_against_live_files(tmp_path):
    src = ROOT / 'projects' / 'animation-manager'
    for name in ('PITCHES.yaml', 'roadmap.yaml'):
        shutil.copy(src / name, tmp_path / name)
    live = yaml.safe_load((src / 'PITCHES.yaml').read_text())
    shipped = next(p['id'] for p in live['pitches'] if p.get('builds'))
    args = _base(tmp_path)
    args[args.index('--released-at') + 1] = '2099-01-01T14:00:00Z'
    assert rar.main([shipped, *args, '--pr', 'silasfelinus/kind_robots#999999']) == 0
    assert yaml.safe_load((tmp_path / 'roadmap.yaml').read_text())
