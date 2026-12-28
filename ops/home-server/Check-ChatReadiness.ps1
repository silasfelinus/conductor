<#
Can Serendipity answer from this computer right now? Read-only.

Starts, stops and changes nothing, loads no model, and prints no names,
messages, tokens or addresses. It never runs a pm2 command, because pm2 starts
a second copy of itself when it cannot reach the first. Paste the whole output.

  powershell -NoProfile -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\Check-ChatReadiness.ps1

Keep this file ASCII-only: Windows PowerShell 5.1 misreads anything else.
#>
[CmdletBinding()]
param([string]$LogPath)

# Not a parameter default: Windows PowerShell 5.1 has no $PSScriptRoot there
# yet when a script with CmdletBinding is started with -File.
if (-not $LogPath) { $LogPath = Join-Path $PSScriptRoot 'logs\kr-relay.out.log' }

$ErrorActionPreference = 'Stop'
$looks = 0

function Say([string]$State, [string]$Text) {
    if ($State -eq 'LOOK') { $script:looks++ }
    Write-Host ('{0,-5} {1}' -f $State, $Text)
}

function Read-Safely([scriptblock]$Read) {
    try { return & $Read } catch { return $null }
}

function Get-Ollama([string]$Path) {
    Read-Safely { Invoke-RestMethod -Uri "http://127.0.0.1:11434$Path" -TimeoutSec 5 }
}

Write-Host 'Serendipity chat check (read-only)'

$commit = Read-Safely { & git -C $PSScriptRoot rev-parse --short HEAD 2>$null }
Say 'INFO' "conductor $commit; reliable-reply update present: $(Test-Path (Join-Path $PSScriptRoot 'relay_guard.py'))"

# --- PM2, relays --------------------------------------------------------------
$processes = @(Read-Safely { Get-CimInstance Win32_Process -Filter "Name='node.exe' OR Name='python.exe'" })
$daemons = @($processes | Where-Object { $_.CommandLine -match 'pm2[\\/]lib[\\/]Daemon\.js' })
$hidden = @($processes | Where-Object { $_.Name -eq 'node.exe' -and -not $_.CommandLine })
$relays = @($processes | Where-Object { $_.CommandLine -match 'relay_media_agent\.py|relay_agent\.py' })
$hiddenNote = if ($hidden.Count) { "; $($hidden.Count) node processes belong to an administrator window" } else { '' }
Say $(if ($daemons.Count -eq 1) { 'OK' } else { 'LOOK' }) "PM2 copies running: $($daemons.Count)$hiddenNote"
Say $(if ($relays.Count -eq 1) { 'OK' } else { 'LOOK' }) "home relays running: $($relays.Count) (should be 1)"

$node = Get-Command node -ErrorAction SilentlyContinue
$pm2 = Get-Command pm2.cmd, pm2 -ErrorAction SilentlyContinue | Select-Object -First 1
$reader = Join-Path $PSScriptRoot 'pm2-read.js'
$apps = $null
if ($node -and $pm2 -and (Test-Path -LiteralPath $reader)) {
    $json = Read-Safely { & $node.Source $reader $pm2.Source 2>$null }
    if ($LASTEXITCODE -eq 0 -and $json) { $apps = @($json | ConvertFrom-Json | ForEach-Object { $_ }) }
}
if ($null -eq $apps) {
    Say 'LOOK' 'PM2 could not be read from this window'
} else {
    foreach ($name in 'kr-relay', 'kr-ollama', 'comfyui') {
        $app = $apps | Where-Object { $_.name -eq $name } | Select-Object -First 1
        if (-not $app) { Say 'LOOK' "$name is not in PM2"; continue }
        $hours = 0
        if ($app.pm2_env.pm_uptime) {
            $started = [DateTimeOffset]::FromUnixTimeMilliseconds([long]$app.pm2_env.pm_uptime)
            $hours = [math]::Round(([DateTimeOffset]::Now - $started).TotalHours, 1)
        }
        Say $(if ($app.pm2_env.status -eq 'online') { 'OK' } else { 'LOOK' }) "$name is $($app.pm2_env.status), up $hours h, $($app.pm2_env.restart_time) restarts"
    }
}

$task = Read-Safely { Get-ScheduledTask -TaskName 'AI-Backends-Healthcheck' }
Say 'INFO' "health check task: $(if ($task) { [string]$task.State } else { 'not found' })"

# --- Chat model ---------------------------------------------------------------
$tags = Get-Ollama '/api/tags'
if (-not $tags) {
    Say 'LOOK' 'the chat model program (Ollama) is not answering'
} else {
    $models = @($tags.models | ForEach-Object { $_.name })
    Say $(if ($models -contains 'qwen3:8b') { 'OK' } else { 'LOOK' }) "chat model qwen3:8b installed: $($models -contains 'qwen3:8b') ($($models.Count) models)"
    $loaded = Get-Ollama '/api/ps'
    $names = @($loaded.models | ForEach-Object { $_.name })
    Say 'INFO' "loaded now: $(if ($names.Count) { $names -join ', ' } else { 'none' })"
}

# --- Room to answer -----------------------------------------------------------
$gpu = Read-Safely { & nvidia-smi --query-gpu=memory.free,memory.total --format=csv,noheader,nounits 2>$null | Select-Object -First 1 }
Say $(if ($gpu) { 'INFO' } else { 'LOOK' }) "graphics memory free, total (MiB): $gpu"
$windows = Read-Safely { Get-CimInstance Win32_OperatingSystem }
$cpu = Read-Safely { Get-CimInstance Win32_Processor | Select-Object -First 1 }
if ($windows) {
    Say 'INFO' ("memory free, total (MiB): {0}, {1}; processor cores: {2}" -f [math]::Round($windows.FreePhysicalMemory / 1024), [math]::Round($windows.TotalVisibleMemorySize / 1024), $cpu.NumberOfCores)
}
$stuck = Test-Path -LiteralPath (Join-Path ([Environment]::GetFolderPath('UserProfile')) '.kind-robots\gpu.quarantine')
Say $(if ($stuck) { 'LOOK' } else { 'OK' }) "graphics card held after an unclean release: $stuck"

# --- What the relay last said -------------------------------------------------
if (-not (Test-Path -LiteralPath $LogPath)) {
    Say 'LOOK' 'relay log not found'
} else {
    $lines = @(Get-Content -LiteralPath $LogPath -Tail 20000 -Encoding UTF8)
    $quiet = [math]::Round(((Get-Date) - (Get-Item -LiteralPath $LogPath).LastWriteTime).TotalMinutes)
    Say 'INFO' "relay last wrote to its log $quiet min ago"
    $facts = [ordered]@{
        'chat turned on'        = 'text scheduler ENABLED'
        'last chat batch'       = 'gpu scheduler: text batch .* done'
        'last wait'             = 'gpu scheduler: hold'
        'last unclean release'  = 'gpu scheduler QUARANTINED'
        'site was unreachable'  = 'text delivery: job='
        'second relay waited'   = 'another relay for'
        'hung loop restarted'   = 'relay loop has not moved'
        'processor answers'     = 'cpu chat: '
    }
    foreach ($label in $facts.Keys) {
        $hits = @($lines | Where-Object { $_ -match $facts[$label] })
        if (-not $hits.Count) { Write-Host ('      {0}: never in this log' -f $label); continue }
        $last = [string]$hits[-1]
        $start = [regex]::Match($last, $facts[$label]).Index
        $text = $last.Substring($start)
        $text = $text -replace 'another relay for \S+', 'another relay' -replace 'ENABLED as .*', 'ENABLED'
        if ($text.Length -gt 140) { $text = $text.Substring(0, 140) }
        Write-Host ('      {0} ({1}x): {2}  {3}' -f $label, $hits.Count, $last.Substring(0, [math]::Min(19, $start)), $text)
    }
    $python = if (Test-Path 'C:\Python312\python.exe') { 'C:\Python312\python.exe' } else { 'python' }
    $timing = Read-Safely { $lines | & $python (Join-Path $PSScriptRoot 'text_latency_report.py') - 2>$null | Out-String | ConvertFrom-Json }
    if (-not $timing) {
        Say 'LOOK' 'reply times could not be read'
    } else {
        Say 'INFO' "replies in this log: $($timing.terminal.durable_done) delivered, $($timing.terminal.failed_attempt) failed tries, $($timing.incomplete_attempts) unfinished"
        $queue = $timing.interactive_first_claim_wait
        if ($queue -and $queue.samples -gt 0) {
            Write-Host ('      interactive first claim: queue median {0} ms, p95 {1} ms ({2} samples)' -f $queue.median_ms, $queue.p95_ms, $queue.samples)
        }
        foreach ($mode in 'cold', 'warm') {
            $row = $timing.residency.$mode
            Write-Host ('      {0} model: first word {1} ms, whole reply {2} ms (median of {3})' -f $mode, $row.executor_first_content.median_ms, $row.durable_done.median_ms, $row.durable_done.samples)
        }
    }
}
Write-Host "Done. $looks line(s) marked LOOK. Nothing was changed."
