"""Check-ChatReadiness.ps1 must get past its first line and to its last."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "ops/home-server/Check-ChatReadiness.ps1"


def test_script_folder_is_not_a_parameter_default():
    # Ferngrotto, 2026-12-27: empty there under Windows PowerShell 5.1 with -File.
    params = re.search(r"^param\((.*)\)$", SCRIPT.read_text(encoding="ascii"), re.MULTILINE)
    assert params and "PSScriptRoot" not in params[1]


def test_runs_to_the_end():
    powershell = shutil.which("powershell") or shutil.which("pwsh")
    if not powershell:
        pytest.skip("PowerShell is required")
    result = subprocess.run([powershell, "-NoProfile", "-NonInteractive", "-File", str(SCRIPT)],
                            capture_output=True, text=True, timeout=120)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Nothing was changed." in result.stdout, result.stdout + result.stderr
