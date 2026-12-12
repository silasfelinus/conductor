<#
text-generation t-012 + t-015: one exclusive GPU window (owner-authorized).

What it does
  1. Pulls Conductor and imports the two staged Qwen3 Q4_K_M GGUFs into Ollama
     as kr-bench-qwen3-4b-q4km / kr-bench-qwen3-8b-q4km (same bytes, digest
     verified; template copied from the library qwen3 tags). Disk only, no GPU.
  2. Starts the window as a one-shot PM2 app "kr-text-bench" (no autorestart),
     so closing Termius cannot interrupt it. The window pauses new art claims,
     waits for the current ComfyUI job, stops live ComfyUI, runs both engines
     (cold load, warm repeats, verified release each cycle), restarts live
     ComfyUI and resumes art. If a release cannot be verified it stops and
     leaves art paused and live ComfyUI stopped for diagnosis.

Receipts: D:\text-generation-receipts\t015-window-<session>.json (+ prepare log).
Follow:   pm2 logs kr-text-bench --lines 40 --nostream
Cleanup:  pm2 delete kr-text-bench   (after it shows stopped)

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\TextGen-4-BenchmarkWindow.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [string]$Authorization = '',
  [int]$Cycles = 3,
  [int]$Repeats = 2,
  [string]$ReceiptDir = 'D:\text-generation-receipts'
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$receipt = Join-Path $ReceiptDir "t015-prepare-$stamp.txt"
function Log([string]$text) { Add-Content -Path $receipt -Value $text; Write-Host $text }
if (-not $Authorization) { $Authorization = "owner authorized in session chat, launched via Termius $stamp" }

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

# Presence check only; the value is never printed. The window reads it from the user environment.
$token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'User')
if (-not $token) { $token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'Process') }
if (-not $token) { Write-Host 'KR_RELAY_TOKEN is not set; the window could not own the art pause. Stopping.'; exit 1 }
$token = $null

if (pm2 ls 2>&1 | ForEach-Object { "$_" } | Select-String -Pattern 'kr-text-bench.*online') {
  Write-Host 'A kr-text-bench window is already running. Follow it with: pm2 logs kr-text-bench --lines 40 --nostream'; exit 1
}

Log "== t-015 prepare $stamp"
Log "-- import staged GGUFs into Ollama (digest-verified, no GPU)"
& $Python (Join-Path $ops 'text_benchmark_window.py') --prepare-ollama 2>&1 | ForEach-Object { Log "$_" }
if ($LASTEXITCODE -ne 0) { Log 'STOPPED: Ollama import failed; nothing was paused.'; exit 1 }

# pm2.cmd, not pm2.ps1: Python's CreateProcess cannot run a PowerShell shim (WinError 193).
$pm2Cmd = (Get-Command pm2.cmd -ErrorAction SilentlyContinue).Source
if (-not $pm2Cmd) { Log 'STOPPED: pm2 not found on PATH; nothing was paused.'; exit 1 }
$config = Join-Path $ReceiptDir 'kr-text-bench.pm2.json'
$app = [ordered]@{
  name = 'kr-text-bench'
  script = (Join-Path $ops 'text_benchmark_window.py')
  interpreter = $Python
  args = @('--live', '--authorize-window', $Authorization, '--cycles', "$Cycles", '--repeats', "$Repeats", '--receipt-dir', $ReceiptDir)
  cwd = $ops
  autorestart = $false
  env = [ordered]@{ PYTHONUNBUFFERED = '1'; PYTHONIOENCODING = 'utf-8'; KR_PM2_CMD = $pm2Cmd }
  out_file = (Join-Path $ReceiptDir 'kr-text-bench.out.log')
  error_file = (Join-Path $ReceiptDir 'kr-text-bench.err.log')
}
# No BOM: Windows PowerShell's UTF8 adds one and pm2's JSON parser rejects it.
$json = @{ apps = @($app) } | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($config, $json, (New-Object System.Text.UTF8Encoding $false))
pm2 delete kr-text-bench 2>&1 | Out-Null
pm2 start $config 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Log 'STOPPED: pm2 could not start the window; nothing was paused.'; exit 1 }
Log "-- window started under PM2 as kr-text-bench ($Cycles cycles x $Repeats repeats)"
Write-Host ''
Write-Host 'The window now runs on its own; closing Termius will not stop it.'
Write-Host 'Follow:  pm2 logs kr-text-bench --lines 40 --nostream'
Write-Host "Receipt: $receipt"
