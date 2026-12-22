# Stage a fresh authoritative checkout; activation is explicit and preserves the old tree.
# Windows PowerShell 5.1 / 7. Never stops services or deletes files.
[CmdletBinding()]
param(
    [string]$CodeRoot = 'D:\code',
    [string[]]$PreserveRelativePath = @(),
    [switch]$InstallDependencies,
    [switch]$Activate,
    [switch]$ConfirmIdle
)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$origin = 'https://github.com/silasfelinus/kind_robots.git'
$root = [IO.Path]::GetFullPath($CodeRoot)
$live = Join-Path $root 'kind_robots'
$stage = Join-Path $root 'kind_robots.recovery-staged'
$backup = Join-Path $root ('kind_robots.backup-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff'))

function Assert-PlainDirectory([string]$Path) {
    $item = Get-Item -LiteralPath $Path -Force
    if (-not $item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'Expected a real local directory (not a junction or symbolic link).'
    }
}

function Assert-PlainRelative([string]$Base, [string]$Relative) {
    # No absolute paths, traversal, alternate data streams or .git internals.
    if ([IO.Path]::IsPathRooted($Relative) -or $Relative -notmatch '^[A-Za-z0-9_. /\\-]+$' -or
        ($Relative -split '[\\/]') -contains '..' -or
        ($Relative -split '[\\/]') -contains '.git' -or
        ($Relative -split '[\\/]') -contains '.worktrees' -or
        ($Relative -split '[\\/]') -contains 'node_modules') {
        throw 'Unsafe preservation path.'
    }
    $full = [IO.Path]::GetFullPath((Join-Path $Base $Relative))
    if (-not $full.StartsWith($Base.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Preservation path leaves checkout.'
    }
    # Reject reparse points in every existing path component.
    $cursor = $Base
    foreach ($part in ($Relative -split '[\\/]')) {
        $cursor = Join-Path $cursor $part
        if (Test-Path -LiteralPath $cursor) {
            $item = Get-Item -LiteralPath $cursor -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw 'Refusing to follow a reparse point during preservation.'
            }
        }
    }
    return $full
}

function Assert-GitMain([string]$Path) {
    $branch = & git -C $Path branch --show-current
    if ($LASTEXITCODE -ne 0 -or $branch -ne 'main') { throw 'Staging checkout is not main.' }
    $remote = & git -C $Path remote get-url origin
    if ($LASTEXITCODE -ne 0 -or $remote -ne $origin) { throw 'Unexpected staging origin.' }
    $head = & git -C $Path rev-parse HEAD
    if ($LASTEXITCODE -ne 0) { throw 'Cannot read staging HEAD.' }
    $upstream = & git -C $Path rev-parse origin/main
    if ($LASTEXITCODE -ne 0 -or $head -ne $upstream) { throw 'Staging HEAD is not origin/main.' }
    $changes = & git -C $Path status --porcelain --untracked-files=no
    if ($LASTEXITCODE -ne 0 -or $changes) { throw 'Staging has tracked modifications.' }
}

function Assert-NoActiveCheckoutConsumers {
    # Windows PowerShell 5.1 rejects JSON objects with keys differing only in
    # case (PM2 may include Path and PATH). Parse in Node and return a fixed
    # decision only. Neither the environment nor process paths are printed.
    $raw = & pm2 jlist
    if ($LASTEXITCODE -ne 0) { throw 'Cannot verify PM2 state; activation refused.' }
    $helper = Join-Path $PSScriptRoot 'pm2-checkout-state.mjs'
    $oldEncoding = $OutputEncoding
    try {
        $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
        $state = $raw | Out-String | & node $helper $live
        $stateExit = $LASTEXITCODE
    } finally {
        $OutputEncoding = $oldEncoding
        $raw = $null
    }
    if ($stateExit -eq 3 -and $state -eq 'BLOCKED') {
        throw 'A PM2 process depends on the old checkout. No services stopped; activation refused.'
    }
    if ($stateExit -ne 0 -or $state -ne 'SAFE') {
        throw 'Cannot establish safe PM2 checkout state; activation refused.'
    }
}

foreach ($cmd in @('git','node','npm','pm2')) {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "Missing required command: $cmd" }
}
Assert-PlainDirectory $root
Assert-PlainDirectory $live
if (-not (Test-Path -LiteralPath (Join-Path $live '.git') -PathType Container)) {
    throw 'Existing Kind Robots checkout could not be verified.'
}
if ($Activate -and -not $ConfirmIdle) {
    throw 'Activation requires -ConfirmIdle only after generation and checkout consumers are idle.'
}

if (-not (Test-Path -LiteralPath $stage)) {
    & git clone --branch main --single-branch $origin $stage
    if ($LASTEXITCODE -ne 0) { throw 'Clone failed; existing checkout unchanged.' }
} else {
    Assert-PlainDirectory $stage
    Assert-GitMain $stage
    & git -C $stage pull --ff-only origin main
    if ($LASTEXITCODE -ne 0) { throw 'Staging update failed; existing checkout unchanged.' }
}
Assert-GitMain $stage
$nodeVersion = & node --version
if ($LASTEXITCODE -ne 0 -or $nodeVersion -notmatch '^v24\.') { throw 'Kind Robots requires Node 24.' }
$npmVersion = & npm --version
if ($LASTEXITCODE -ne 0 -or $npmVersion -notmatch '^11\.') { throw 'Kind Robots requires npm 11.' }
if (-not (Test-Path -LiteralPath (Join-Path $stage 'package-lock.json') -PathType Leaf)) {
    throw 'Authoritative package lock missing.'
}

# Only explicit local files plus ignored, root-level dotenv files are migrated.
# No worktrees, node_modules, logs, history or tracked overrides.
$dotenv = @(Get-ChildItem -LiteralPath $live -Force -File | Where-Object {
    $_.Name -match '^\.env($|\.)' -and $_.Name -notmatch '\.(example|sample|template)$'
} | ForEach-Object { $_.Name })
$files = @($dotenv + $PreserveRelativePath | Select-Object -Unique)
$copied = 0
foreach ($relative in $files) {
    $from = Assert-PlainRelative $live $relative
    $to = Assert-PlainRelative $stage $relative
    if (-not (Test-Path -LiteralPath $from -PathType Leaf)) { throw 'Preservation file missing or not a regular file.' }
    $tracked = & git -C $stage ls-files -- $relative
    if ($LASTEXITCODE -ne 0 -or $tracked) { throw 'Preservation would overwrite an authoritative tracked file or Git check failed.' }
    # Secrets must stay ignored by Git. Explicit local scripts must be ignored too.
    & git -C $stage check-ignore -q -- $relative
    if ($LASTEXITCODE -ne 0) {
        if ($PreserveRelativePath -notcontains $relative) {
            throw 'A dotenv target is not Git-ignored. Old checkout retained; no secret was copied.'
        }
        # Explicitly selected local-only file, never a tracked override.
        $exclude = Join-Path $stage '.git\info\exclude'
        $pattern = '/' + ($relative.Replace('\', '/').Replace(' ', '\ '))
        Add-Content -LiteralPath $exclude -Value $pattern -Encoding ASCII
        & git -C $stage check-ignore -q -- $relative
        if ($LASTEXITCODE -ne 0) { throw 'Could not establish a Git exclusion; no file copied.' }
    }
    if (Test-Path -LiteralPath $to) {
        # Do not overwrite a staged local file (may have been edited after staging).
        Write-Host 'A preserved file already exists in staging; left it unchanged.'
        continue
    }
    $parent = Split-Path -Parent $to
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
    Copy-Item -LiteralPath $from -Destination $to
    $copied++
}
Write-Host "Preserved $copied local file(s) without reading their contents."
Assert-GitMain $stage

if ($InstallDependencies) {
    if (-not $ConfirmIdle) { throw 'Dependency installation requires -ConfirmIdle to avoid competing with active generation.' }
    Push-Location -LiteralPath $stage
    try {
        # No migration/build/deploy commands. Package lifecycle scripts are disabled.
        & npm ci --ignore-scripts --no-audit --no-fund
        if ($LASTEXITCODE -ne 0) { throw 'Staged dependency installation failed.' }
    } finally { Pop-Location }
}
Write-Host "Fresh main staged at $stage. Current checkout untouched."
if (-not $Activate) {
    Write-Host 'When idle: rerun with -InstallDependencies -Activate -ConfirmIdle (and any explicit preservation paths).'
    exit 0
}

if (-not (Test-Path -LiteralPath (Join-Path $stage 'node_modules') -PathType Container)) {
    throw 'Stage dependencies first with -InstallDependencies -ConfirmIdle.'
}
Push-Location -LiteralPath $stage
try {
    & npm ls --depth=0 --silent | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Staged dependency tree failed verification; activation refused.' }
} finally { Pop-Location }
Assert-GitMain $stage
Assert-NoActiveCheckoutConsumers
if (Test-Path -LiteralPath $backup) { throw 'Backup destination already exists.' }

# Same-volume renames. No deletion, no resets, no service restarts.
[IO.Directory]::Move($live, $backup)
try {
    [IO.Directory]::Move($stage, $live)
    Assert-GitMain $live
} catch {
    # If the fresh tree was moved, preserve it at its original staging path.
    if ((Test-Path -LiteralPath $live) -and -not (Test-Path -LiteralPath $stage)) {
        [IO.Directory]::Move($live, $stage)
    }
    if (-not (Test-Path -LiteralPath $live)) {
        [IO.Directory]::Move($backup, $live)
    }
    throw 'Activation failed; attempted rollback. Inspect the retained checkout paths before retrying.'
}
Write-Host "Activated authoritative main. Old checkout retained at $backup."
Write-Host 'Dependency tree verified; lifecycle scripts were not run. No services restarted or database migrations executed.'
