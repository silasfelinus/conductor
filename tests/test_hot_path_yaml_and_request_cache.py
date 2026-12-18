"""Hot-path speedups must not change results (Lightweight Conductor, 2026-12-18).

The selector and claim/close helpers parse every roadmap with libyaml's
CSafeLoader, and select_role() reuses identical GitHub GETs within one run.
"""

from pathlib import Path
from unittest import mock

import pytest
import yaml

import scripts.run_worker as run_worker
import scripts.select_role as select_role

ROOT = Path(__file__).resolve().parents[1]


def test_fast_loader_matches_python_safe_loader_on_every_roadmap():
    if not hasattr(yaml, "CSafeLoader"):
        pytest.skip("PyYAML built without libyaml")
    assert run_worker._SAFE_LOADER is yaml.CSafeLoader
    paths = sorted(ROOT.glob("projects/*/roadmap.yaml")) + [ROOT / "project-overrides.yaml"]
    assert paths
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert run_worker._safe_load(text) == yaml.safe_load(text), path


def test_select_role_reuses_identical_github_gets_within_one_run():
    calls = []

    def fake_uncached(url, token):
        calls.append(url)
        return []

    def fake_select(**kwargs):
        select_role.list_open_prs("o/r", "")
        select_role.list_open_prs("o/r", "")
        select_role.list_open_prs("o/other", "")
        return {"role": "idle"}

    with mock.patch.object(select_role, "_gh_request_uncached", side_effect=fake_uncached), \
            mock.patch.object(select_role, "_select_role_uncached", side_effect=fake_select):
        assert select_role.select_role() == {"role": "idle"}
        assert len(calls) == 2
        # Outside a select_role() run nothing is cached.
        assert select_role._request_cache is None
        select_role.list_open_prs("o/r", "")
        assert len(calls) == 3


def test_request_cache_is_cleared_when_selection_raises():
    with mock.patch.object(select_role, "_select_role_uncached", side_effect=RuntimeError("boom")):
        with pytest.raises(RuntimeError):
            select_role.select_role()
    assert select_role._request_cache is None
