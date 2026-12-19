<#
serendipity t-027 step 3: one exclusive GPU window for local speech (owner-authorized).

Starts the window as a one-shot PM2 app "kr-speech-bench" (no autorestart), so
closing Termius cannot interrupt it. It times native SAPI on the same lines,
pauses new art claims, waits for the current ComfyUI job, stops live ComfyUI,
then for each cycle and model size starts the isolated speech ComfyUI
(loopback 8192, offline), renders cold and warm lines, verifies the GPU is
released, and finally restarts live ComfyUI and resumes art. If a release
cannot be verified it stops and leaves art paused and live ComfyUI stopped.

Receipts: D:\speech-receipts\t027-window-<session>.json
Follow:   pm2 logs kr-speech-bench --lines 40 --nostream
Cleanup:  pm2 delete kr-speech-bench   (after it shows stopped)

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\SpeechGen-3-BenchmarkWindow.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [string]$Authorization = '',
  [int]$Cycles = 2,
  [int]$Repeats = 1,
  [string]$ReceiptDir = 'D:\speech-receipts'
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
if (-not $Authorization) { $Authorization = "owner authorized in session chat, launched via Termius $stamp" }

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

# Presence check only; the value is never printed.
$token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'User')
if (-not $token) { $token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'Process') }
if (-not $token) { Write-Host 'KR_RELAY_TOKEN is not set; the window could not own the art pause. Stopping.'; exit 1 }
$token = $null

if (pm2 ls 2>&1 | ForEach-Object { "$_" } | Select-String -Pattern 'kr-(speech|text)-bench.*online') {
  Write-Host 'A benchmark window is already running. Check: pm2 ls'; exit 1
}
$pm2Cmd = (Get-Command pm2.cmd -ErrorAction SilentlyContinue).Source
if (-not $pm2Cmd) { Write-Host 'pm2 not found on PATH; nothing was paused.'; exit 1 }
$config = Join-Path $ReceiptDir 'kr-speech-bench.pm2.json'
$app = [ordered]@{
  name = 'kr-speech-bench'
  script = (Join-Path $ops 'speech_benchmark_window.py')
  interpreter = $Python
  args = @('--live', '--authorize-window', $Authorization, '--cycles', "$Cycles", '--repeats', "$Repeats", '--receipt-dir', $ReceiptDir)
  cwd = $ops
  autorestart = $false
  env = [ordered]@{ PYTHONUNBUFFERED = '1'; PYTHONIOENCODING = 'utf-8'; KR_PM2_CMD = $pm2Cmd }
  out_file = (Join-Path $ReceiptDir 'kr-speech-bench.out.log')
  error_file = (Join-Path $ReceiptDir 'kr-speech-bench.err.log')
}
$json = @{ apps = @($app) } | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($config, $json, (New-Object System.Text.UTF8Encoding $false))
pm2 delete kr-speech-bench 2>&1 | Out-Null
pm2 start $config 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'pm2 could not start the window; nothing was paused.'; exit 1 }
Write-Host ''
Write-Host "Window started under PM2 as kr-speech-bench ($Cycles cycles x $Repeats repeats)."
Write-Host 'Closing Termius will not stop it.'
Write-Host 'Follow:  pm2 logs kr-speech-bench --lines 40 --nostream'
