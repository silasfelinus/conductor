"""The guided 3D adaptation spec stays aligned with the existing Rainbow route and canon."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "projects" / "rainbow-bullet-hell-space-princess"
SPEC = PROJECT / "guided3dRoute.json"
VALIDATOR = PROJECT / "validate_guided_3d.py"


def test_guided_3d_spec_validates():
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), str(SPEC)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS:" in result.stdout


def test_guided_3d_spec_rejects_online_multiplayer(tmp_path):
    spec = json.loads(SPEC.read_text())
    spec["preserve"]["onlineMultiplayer"] = True
    bad = tmp_path / "guided3dRoute.json"
    bad.write_text(json.dumps(spec))
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), str(bad)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "online multiplayer stays waived" in result.stdout


def test_guided_3d_spec_rejects_replacing_a_canon_boss(tmp_path):
    spec = json.loads(SPEC.read_text())
    spec["bosses"][0]["name"] = "Meowpocalypse"
    bad = tmp_path / "guided3dRoute.json"
    bad.write_text(json.dumps(spec))
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), str(bad)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "nine established bosses" in result.stdout
