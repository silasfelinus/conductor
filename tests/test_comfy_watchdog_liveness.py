"""Run the ComfyUI watchdog's decision regressions with a real PowerShell."""
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_comfy_watchdog_liveness():
    powershell = shutil.which("powershell") or shutil.which("pwsh")
    if not powershell:
        pytest.skip("PowerShell is required for this Windows watchdog test")
    script = ROOT / "ops" / "home-server" / "Test-ComfyLiveness.ps1"
    result = subprocess.run(
        [powershell, "-NoProfile", "-NonInteractive", "-File", str(script)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "ComfyUI watchdog decisions passed" in result.stdout
