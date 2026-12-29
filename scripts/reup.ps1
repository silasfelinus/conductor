# Reup-Ferngrotto.ps1
# Windows PowerShell 5.1 / PowerShell 7. Run as your usual Ferngrotto user.
# Defaults match the existing Holodeck setup. No changes to permissions.
[CmdletBinding()]
param(
    [string]$CodeRoot = 'D:\code',
    [string]$MediaRoot = 'D:\holodeck-media',
    [string[]]$ExtraRepos = @(),
    # Use ONLY after confirming no active ArtJob, TextJob, mesh or delivery work.
    [switch]$RestartIdleRelay,
    [switch]$Preview,
    [switch]$AlexandriaOnly,
    [switch]$UpdateAlexandria,
    [switch]$SkipAlexandria
)

$ErrorActionPreference = 'Stop'
# Native exit codes are checked explicitly (including PowerShell 7).
$PSNativeCommandUseErrorActionPreference = $false
$failed = @()
$pulled = @()
$skipped = @()

if (($AlexandriaOnly -or $UpdateAlexandria) -and $SkipAlexandria) { throw 'Choose AlexandriaOnly or SkipAlexandria, not both.' }
if (-not $SkipAlexandria) {
    Write-Host "`n== Alexandria ==" -ForegroundColor Cyan
    if ($UpdateAlexandria) {
        . (Join-Path $PSScriptRoot 'reup-alexandria-update.ps1')
        $failed += @(Invoke-ReupAlexandriaUpdate -Preview:$Preview)
    } else {
        . (Join-Path $PSScriptRoot 'reup-alexandria.ps1')
        $failed += @(Test-ReupAlexandria -Preview:$Preview)
    }
    if ($AlexandriaOnly) {
        if ($failed.Count) { Write-Warning ('Incomplete: ' + ($failed -join ', ')); exit 1 }
        if ($Preview) { Write-Host 'Preview only: no network requests or deployment.' }
        exit 0
    }
}


function Write-Step([string]$Message) {
    Write-Host "`n== $Message ==" -ForegroundColor Cyan
}

function Update-Repo([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) {
        return 'missing'
    }
    if (-not (Test-Path -LiteralPath (Join-Path $Path '.git'))) {
        Write-Warning "Not a Git checkout: $Path"
        return 'failed'
    }
    $branch = & git -C $Path branch --show-current
    if ($LASTEXITCODE -ne 0 -or $branch -ne 'main') {
        Write-Warning "Skipped $Path (not on main)."
        return 'failed'
    }
    if (-not $Preview) {
        & git -C $Path fetch origin main | Out-Host
        if ($LASTEXITCODE -ne 0) { Write-Warning "Fetch failed: $Path"; return 'failed' }
    }
    $counts = & git -C $Path rev-list --left-right --count HEAD...origin/main
    if ($LASTEXITCODE -ne 0 -or ($counts -notmatch '^\s*(\d+)\s+(\d+)\s*$')) {
        Write-Warning "Cannot establish origin/main divergence: $Path"
        return 'failed'
    }
    $ahead = [long]$Matches[1]
    $behind = [long]$Matches[2]
    Write-Host "Local-only commits: $ahead; remote-only commits: $behind"
    if ($ahead -gt 0) {
        Write-Warning "Skipped $Path (local commits differ from authoritative main)."
        if ((Split-Path -Leaf $Path) -eq 'kind_robots') {
            Write-Host 'Stage a fresh checkout with scripts/recover-kind-robots.ps1; existing checkout is preserved.'
        }
        return 'failed'
    }
    $changes = & git -C $Path status --porcelain --untracked-files=no
    if ($LASTEXITCODE -ne 0 -or $changes) {
        Write-Warning "Skipped $Path (tracked changes or status error)."
        return 'failed'
    }
    if ($Preview) {
        Write-Host "Would fast-forward origin/main: $Path"
        return 'preview'
    }
    # Don't capture secrets or credentials. Git refuses non-fast-forward updates.
    & git -C $Path merge --ff-only origin/main | Out-Host
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Pull failed: $Path"
        return 'failed'
    }
    return 'pulled'
}

# PM2 started from an administrator window or SSH refuses a normal window with
# EPERM. Goes through cmd so stderr cannot trip ErrorActionPreference on 5.1.
function Test-Pm2Blocked {
    $text = (& cmd.exe /d /c 'pm2 pid kr-relay 2>&1') | Out-String
    return ($text -match 'EPERM')
}

# Save the app list and stop an administrator-owned PM2, after one Windows
# permission prompt. Returns $true once it is stopped.
function Stop-AdminPm2 {
    Write-Host 'PM2 is running as administrator, so this window cannot control it.'
    Write-Host 'Restarting it under your normal login. Click Yes when Windows asks.'
    Write-Host 'This interrupts ComfyUI, relay, training and import work. Click No to leave it alone.'
    try {
        # Stops PM2 only if the app list was saved first.
        $stop = Start-Process cmd.exe -Verb RunAs -Wait -PassThru -ArgumentList '/c pm2 save && pm2 kill'
    } catch {
        Write-Warning 'Permission was not given. PM2 was left running as it was.'
        return $false
    }
    if ($stop.ExitCode -ne 0) {
        Write-Warning "PM2 could not be saved and stopped (exit $($stop.ExitCode))."
        return $false
    }
    return $true
}

# pm2 restart can leave the old relay alive, and PM2 starts another one when it
# finally exits, so two ran at once (Ferngrotto, 2026-12-25). Call this only
# while PM2 has kr-relay stopped.
function Stop-LeftoverRelays {
    $left = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" |
        Where-Object { $_.CommandLine -match 'relay_(media_)?agent\.py' })
    foreach ($process in $left) {
        Write-Host "Stopping a relay PM2 left running (PID $($process.ProcessId))."
        Stop-Process -Id $process.ProcessId -Force -ErrorAction SilentlyContinue
    }
}

foreach ($program in @('git', 'node', 'pm2')) {
    if (-not (Get-Command $program -ErrorAction SilentlyContinue)) {
        throw "Required command not found: $program"
    }
}

$required = @('conductor', 'kind_robots', 'holodeck')
$optional = @('serendipity-voice')
# ExtraRepos can be checkout folder names under CodeRoot or absolute paths.
$repos = @($required + $optional + $ExtraRepos | Select-Object -Unique)
$holodeckUpdated = $false
foreach ($repo in $repos) {
    $path = if ([IO.Path]::IsPathRooted($repo)) { $repo } else { Join-Path $CodeRoot $repo }
    Write-Step "Updating $repo"
    $result = Update-Repo $path
    switch ($result) {
        'pulled' {
            $pulled += $repo
            if ($repo -eq 'holodeck') { $holodeckUpdated = $true }
        }
        'preview' {
            if ($repo -eq 'holodeck') { $holodeckUpdated = $true }
        }
        'missing' {
            if ($optional -contains $repo) {
                $skipped += $repo
                Write-Host "Optional checkout not present: $path"
            } else {
                $failed += $repo
                Write-Warning "Checkout not found: $path"
            }
        }
        default { $failed += $repo }
    }
}

$pm2Blocked = $false
$pm2Restarted = $false
if (-not $Preview -and (Test-Pm2Blocked)) {
    Write-Step 'PM2'
    if (Stop-AdminPm2) {
        # Not piped or captured: the PM2 daemon this starts could hold a pipe open.
        & pm2.cmd resurrect
        if ($LASTEXITCODE -ne 0) {
            Write-Warning 'PM2 stopped, but its apps did not all start again. Run: pm2.cmd resurrect'
        } elseif (Test-Pm2Blocked) {
            Write-Warning 'Something started PM2 as administrator again first. Run this script again.'
        } else {
            $pm2Restarted = $true
        }
    }
    $pm2Blocked = -not $pm2Restarted
    if ($pm2Blocked) { $failed += 'PM2 access' }
}

Write-Step 'Holodeck'
$holodeck = Join-Path $CodeRoot 'holodeck'
$launcher = Join-Path $holodeck 'tools\holodeck-up.mjs'
$config = Join-Path $MediaRoot 'holodeck-up.json'
if (-not $holodeckUpdated) {
    Write-Warning 'Holodeck was not successfully updated; not restarting an uncertain checkout.'
    $failed += 'Holodeck startup'
} elseif ($pm2Blocked) {
    Write-Warning 'Not started: this window cannot control PM2 (see above).'
    $failed += 'Holodeck startup'
} elseif (-not (Test-Path -LiteralPath $launcher -PathType Leaf) -or
          -not (Test-Path -LiteralPath $config -PathType Leaf)) {
    Write-Warning "Launcher or prior startup configuration missing. Expected $launcher and $config."
    $failed += 'Holodeck startup'
} elseif ($Preview) {
    Write-Host "Would run node $launcher --media $MediaRoot"
} else {
    # Existing launcher builds a fresh release, restarts only its PM2 services,
    # verifies the served build, and restores remembered feature settings.
    Push-Location -LiteralPath $holodeck
    try {
        & node $launcher --media $MediaRoot
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "Holodeck launcher failed (exit $LASTEXITCODE). Check the privacy-safe startup code above; configuration was not reset."
            $failed += 'Holodeck startup'
        }
    } finally {
        Pop-Location
    }
}

Write-Step 'Relay'
if ($Preview) {
    Write-Host 'Would inspect kr-relay PID; leave a running relay alone unless -RestartIdleRelay was supplied.'
} elseif ($pm2Blocked) {
    Write-Warning 'Not checked: this window cannot control PM2 (see above).'
    $failed += 'Relay status'
} else {
    # pm2 pid is used instead of jlist/env, so credentials are never printed.
    $pidLines = @(& pm2 pid kr-relay)
    $pidExit = $LASTEXITCODE
    $numeric = @($pidLines | ForEach-Object { "$_".Trim() } | Where-Object { $_ -match '^\d+$' })
    if ($pidExit -ne 0 -or $numeric.Count -ne 1) {
        Write-Warning 'Could not establish relay process state. No restart attempted.'
        $failed += 'Relay status'
    } elseif ($numeric[0] -eq '0' -or $RestartIdleRelay) {
        & pm2 stop kr-relay | Out-Host
        if ($LASTEXITCODE -eq 0) { Stop-LeftoverRelays }
        # Never pass --update-env: retain the registered PM2 environment.
        & pm2 restart kr-relay
        if ($LASTEXITCODE -ne 0) {
            $failed += 'Relay restart'
        } else {
            Start-Sleep -Seconds 3
            $newPid = @(& pm2 pid kr-relay | ForEach-Object { "$_".Trim() } | Where-Object { $_ -match '^[1-9]\d*$' })
            if ($LASTEXITCODE -ne 0 -or $newPid.Count -ne 1) {
                Write-Warning 'Relay did not return a running PID.'
                $failed += 'Relay verification'
            } else {
                Write-Host 'Relay is running (PM2 PID confirmed; job processing not independently verified).'
                & pm2 save
                if ($LASTEXITCODE -ne 0) { $failed += 'PM2 save' }
            }
        }
    } else {
        Write-Host 'Relay is running; left it alone to preserve active work.'
        Write-Host 'Use -RestartIdleRelay only after checking that no generation or delivery work is active.'
    }
    & pm2 status
    if ($LASTEXITCODE -ne 0) { $failed += 'PM2 status' }
}

Write-Step 'Summary'
if ($Preview) { Write-Host 'Preview only: no pulls, rebuilds or restarts performed.' }
if ($pulled.Count) { Write-Host ('Updated: ' + ($pulled -join ', ')) }
if ($skipped.Count) { Write-Host ('Optional checkout absent: ' + ($skipped -join ', ')) }
if ($pm2Restarted) {
    Write-Host 'PM2 and all its services were restarted under your normal login.'
} elseif (-not $pm2Blocked) {
    Write-Host 'ComfyUI, Ollama, kr-download, and other PM2 services were not restarted.'
}
if ($failed.Count) {
    Write-Warning ('Incomplete: ' + ($failed -join ', '))
    exit 1
}
Write-Host 'Maintenance checks completed.' -ForegroundColor Green
exit 0
