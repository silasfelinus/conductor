<#
text-generation t-021: owner-run mixed text + art load on Ferngrotto.

Precondition: kr-relay runs with KR_TEXT_JOBS_ENABLED=1 (pm2 logs kr-relay
shows "text scheduler ENABLED") and the text lane is not paused.

What it does
  Pulls Conductor, then starts text_mixed_load.py as a one-shot PM2 app
  "kr-text-mixed" (no autorestart) so closing Termius cannot interrupt it:
  a 15-minute art-only observation, then a 30-minute window with 12 synthetic
  text jobs (urgent, normal, JSON todos; qwen3:4b and qwen3:8b) while art keeps
  running. It never pauses art, changes models or creates Todos. With
  -RestartRelay it restarts kr-relay once mid-run to prove recovery.

Receipt: D:\text-generation-receipts\t021-mixed-<stamp>.json
Follow:  pm2 logs kr-text-mixed --lines 40 --nostream
Cleanup: pm2 delete kr-text-mixed   (after it shows stopped)

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\TextGen-5-MixedLoad.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [int]$Jobs = 12,
  [int]$Minutes = 30,
  [int]$BaselineMinutes = 15,
  [switch]$RestartRelay,
  [ValidateRange(0, 2147483647)][int]$TodoProject = 0,
  [string]$ReceiptDir = 'D:\text-generation-receipts'
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

# Presence checks only; values are never printed.
$token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'User')
if (-not $token) { $token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'Process') }
if (-not $token) { Write-Host 'KR_RELAY_TOKEN is not set. Stopping.'; exit 1 }
$token = $null
$enabled = [Environment]::GetEnvironmentVariable('KR_TEXT_JOBS_ENABLED', 'User')
if ($enabled -ne '1') { Write-Host 'KR_TEXT_JOBS_ENABLED is not 1 for this user; enable the scheduler first.'; exit 1 }

if (pm2 ls 2>&1 | ForEach-Object { "$_" } | Select-String -Pattern 'kr-text-mixed.*online') {
  Write-Host 'A kr-text-mixed run is already going. Follow it with: pm2 logs kr-text-mixed --lines 40 --nostream'; exit 1
}

$pm2Cmd = (Get-Command pm2.cmd -ErrorAction SilentlyContinue).Source
$argsList = @('--jobs', "$Jobs", '--minutes', "$Minutes", '--baseline-minutes', "$BaselineMinutes", '--receipt-dir', $ReceiptDir)
if ($RestartRelay) { $argsList += '--restart-relay' }
if ($TodoProject -gt 0) { $argsList += @('--todo-project', "$TodoProject") }
$config = Join-Path $ReceiptDir 'kr-text-mixed.pm2.json'
$app = [ordered]@{
  name = 'kr-text-mixed'
  script = (Join-Path $ops 'text_mixed_load.py')
  interpreter = $Python
  args = $argsList
  cwd = $ops
  autorestart = $false
  env = [ordered]@{ PYTHONUNBUFFERED = '1'; PYTHONIOENCODING = 'utf-8' }
  out_file = (Join-Path $ReceiptDir 'kr-text-mixed.out.log')
  error_file = (Join-Path $ReceiptDir 'kr-text-mixed.err.log')
}
if ($pm2Cmd) { $app.env.PATH = "$(Split-Path $pm2Cmd);$env:PATH" }
# No BOM: Windows PowerShell's UTF8 adds one and pm2's JSON parser rejects it.
$json = @{ apps = @($app) } | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($config, $json, (New-Object System.Text.UTF8Encoding $false))
pm2 delete kr-text-mixed 2>&1 | Out-Null
pm2 start $config 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'pm2 could not start the run; nothing was changed.'; exit 1 }
Write-Host "Started kr-text-mixed: about $($BaselineMinutes + $Minutes) minutes."
Write-Host 'Follow:  pm2 logs kr-text-mixed --lines 40 --nostream'
Write-Host "Receipt: $ReceiptDir\t021-mixed-<stamp>.json"
