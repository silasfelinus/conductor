"""Run the real update script with stand-ins: it must leave exactly one relay."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "reup.ps1"

# One relay PM2 manages (200) and one it left behind (100). As on Windows, a
# leftover that ends while the app is on makes PM2 start another.
STAND_INS = r"""
$global:relays = @(100, 200); $global:appOn = $true; $global:steps = @()
function global:git {
    $global:LASTEXITCODE = 0
    if ($args -contains '--show-current') { 'main' }
    elseif ($args -contains 'rev-list') { '0 0' }
}
function global:node { $global:LASTEXITCODE = 0 }
function global:cmd.exe { $global:LASTEXITCODE = 0; '200' }
function global:pm2 {
    $global:LASTEXITCODE = 0
    if ($args[0] -eq 'pid') { return '200' }
    if ($args[0] -eq 'stop') {
        $global:steps += 'stop'
        if ($env:REUP_STOP_FAILS) { $global:LASTEXITCODE = 1; return }
        $global:appOn = $false; $global:relays = @($global:relays | Where-Object { $_ -ne 200 })
    }
    if ($args[0] -eq 'restart') {
        $global:steps += 'restart'
        $global:appOn = $true
        if ($global:relays -notcontains 200) { $global:relays += 200 }
    }
}
function global:Get-CimInstance {
    foreach ($id in $global:relays) {
        [pscustomobject]@{ ProcessId = $id; CommandLine = 'python.exe relay_media_agent.py' }
    }
    [pscustomobject]@{ ProcessId = 7; CommandLine = 'python.exe main.py --port 8188' }
    [pscustomobject]@{ ProcessId = 8; CommandLine = 'python.exe relay_download_agent.py' }
}
function global:Stop-Process {
    param($Id, [switch]$Force, $ErrorAction)
    $global:steps += "kill $Id"
    $global:relays = @($global:relays | Where-Object { $_ -ne $Id })
    if ($global:appOn) { $global:relays += 300 }
}
function global:Start-Sleep { }
"""


def run_update(tmp_path, **env):
    powershell = shutil.which("pwsh") or shutil.which("powershell")
    if not powershell:
        pytest.skip("PowerShell is required")
    for repo in ("conductor", "kind_robots", "holodeck"):
        (tmp_path / "code" / repo / ".git").mkdir(parents=True)
    (tmp_path / "code/holodeck/tools").mkdir()
    (tmp_path / "code/holodeck/tools/holodeck-up.mjs").write_text("")
    (tmp_path / "media").mkdir()
    (tmp_path / "media/holodeck-up.json").write_text("{}")
    wrapper = tmp_path / "run.ps1"
    wrapper.write_text(
        STAND_INS + f"\n& '{SCRIPT}' -CodeRoot '{tmp_path / 'code'}' -MediaRoot '{tmp_path / 'media'}'"
        " -RestartIdleRelay\n"
        "\"STEPS: $($global:steps -join ', ')\"\n\"RELAYS: $($global:relays -join ', ')\"\n",
        encoding="ascii")
    result = subprocess.run([powershell, "-NoProfile", "-NonInteractive", "-File", str(wrapper)],
                            capture_output=True, text=True, timeout=120, env={**os.environ, **env})
    return result.stdout + result.stderr


def test_update_leaves_exactly_one_relay(tmp_path):
    out = run_update(tmp_path)
    assert "STEPS: stop, kill 100, restart" in out, out
    assert "RELAYS: 200" in out.splitlines(), out


def test_nothing_is_killed_when_pm2_does_not_stop_the_app(tmp_path):
    out = run_update(tmp_path, REUP_STOP_FAILS="1")
    assert "kill" not in out.split("STEPS:")[1], out
