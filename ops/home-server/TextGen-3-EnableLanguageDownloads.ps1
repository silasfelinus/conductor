<#
text-generation t-013: live end-to-end language-model download through kr-download.

BEFORE running: on kindrobots.org, Admin > Resources > Language models, queue
  - Ollama  qwen3:4b  and  qwen3:8b
  - GGUF    Qwen/Qwen3-4B-GGUF  Qwen3-4B-Q4_K_M.gguf  and  Qwen/Qwen3-8B-GGUF  Qwen3-8B-Q4_K_M.gguf
(about 15 GB total on D:; downloads only, no inference or GPU use).

This script persistently opts kr-download into language downloads
(KR_LANGUAGE_DOWNLOAD_CAPABILITIES=gguf,ollama, user scope) and re-creates only
the kr-download PM2 app so the setting takes effect (pm2 restart does not
re-read ecosystem.config.js). An in-flight art model download is released by
the agent's shutdown handler and retried. It then watches for up to
-WaitMinutes and records what landed. Undo: set the variable to '' and rerun.

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\TextGen-3-EnableLanguageDownloads.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Capabilities = 'gguf,ollama',
  [int]$WaitMinutes = 60,
  [string]$ReceiptDir = 'D:\text-generation-receipts'
)
# Continue: Windows PowerShell turns ordinary native stderr (git, pip) into
# terminating errors under Stop. Each step checks its exit code instead.
$ErrorActionPreference = 'Continue'
# UTF-8 so pm2's box-drawing table and Python output are not garbled.
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$receipt = Join-Path $ReceiptDir "t013-downloads-$stamp.txt"
function Log([string]$text) { Add-Content -Path $receipt -Value $text; Write-Host $text }

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

# Presence check only; the value is never printed. The PM2 app reads it from this shell.
$token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'Process')
if (-not $token) { $token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'User') }
if (-not $token) { $token = [Environment]::GetEnvironmentVariable('KR_RELAY_TOKEN', 'Machine') }
if (-not $token) { Write-Host 'KR_RELAY_TOKEN is not set for this user; kr-download would start without credentials. Stopping.'; exit 1 }
$env:KR_RELAY_TOKEN = $token
Remove-Variable token

[Environment]::SetEnvironmentVariable('KR_LANGUAGE_DOWNLOAD_CAPABILITIES', $Capabilities, 'User')
$env:KR_LANGUAGE_DOWNLOAD_CAPABILITIES = $Capabilities
Log "Capabilities set: '$Capabilities' at $(Get-Date -Format o)"

Push-Location $ops
try {
  pm2 delete kr-download | Out-Null
  pm2 start ecosystem.config.js --only kr-download
  if ($LASTEXITCODE -ne 0) { Write-Host 'pm2 start kr-download failed; check pm2 logs kr-download.'; exit 1 }
  pm2 save | Out-Null
} finally { Pop-Location }
Log ((pm2 ls) | Out-String)

$deadline = (Get-Date).AddMinutes($WaitMinutes)
$gguf = 'D:\language-models\gguf'
do {
  Start-Sleep -Seconds 60
  $files = @(Get-ChildItem $gguf -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -ne '.part' })
  $models = (& 'D:\ollama\ollama.exe' list 2>&1 | Out-String)
  $done = ($files.Count -ge 2) -and ($models -match 'qwen3:4b') -and ($models -match 'qwen3:8b')
  Write-Host "$(Get-Date -Format t): $($files.Count) GGUF staged; waiting for downloads..."
} until ($done -or (Get-Date) -gt $deadline)

Log "`n===== staged GGUF (name = SHA-256 digest) ====="
Log ((Get-ChildItem $gguf -File -ErrorAction SilentlyContinue | Select-Object Name, Length | Format-Table -AutoSize) | Out-String)
Log "`n===== ollama list ====="
Log $models
Log "`n===== kr-download language lines (last 400 log lines) ====="
$logFile = Join-Path $ops 'logs\kr-download.out.log'
if (Test-Path $logFile) {
  Log ((Get-Content $logFile -Tail 400 | Select-String -Pattern 'language|gguf|ollama') | Out-String)
} else { Log 'kr-download.out.log not found; run: pm2 logs kr-download --lines 200' }
Write-Host "`nReceipt: $receipt"
