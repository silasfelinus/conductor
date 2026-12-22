<#
serendipity t-027 step 2: stage the isolated speech runtime (owner-authorized).

  1. Pinned Qwen3-TTS CustomVoice 0.6B and 1.7B snapshots: reuses a verified
     copy in a known root, otherwise downloads about 7 GB from the pinned
     Hugging Face revisions and verifies every file before publishing.
  2. Pinned ComfyUI-QwenTTS node into D:\comfy-speech-benchmark\custom_nodes.
  3. The hash-locked overlay from step 1 into D:\comfy-speech-benchmark\site-overlay
     (--no-deps --require-hashes --only-binary), then an import check that
     torchaudio matches the shared torch build.

Never changes the text venv, live ComfyUI (D:\comfy\comfy-fast), PM2 or the
GPU, and launches no engine.

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\SpeechGen-2-Stage.ps1

It uses the newest compatible check from step 1; -Resolution picks another.
#>
param(
  [string]$Resolution = 'latest',
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [string]$Authorization = '',
  [string]$ReceiptDir = 'D:\speech-receipts'
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$receipt = Join-Path $ReceiptDir "t027-stage-$stamp.txt"
function Log([string]$text) { Add-Content -Path $receipt -Value $text; Write-Host $text }
if (-not $Authorization) { $Authorization = "owner ran SpeechGen-2 on Ferngrotto $stamp" }

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

Log "== t-027 speech staging $stamp"
Log '-- pinned speech model snapshots (reuse verified, else download and verify)'
& $Python (Join-Path $ops 'stage_comfy_speech_models.py') --stage --authorize-staging $Authorization 2>&1 | ForEach-Object { Log "$_" }
if ($LASTEXITCODE -ne 0) { Log "STOPPED: model staging failed. Receipt: $receipt"; exit 1 }

Log '-- pinned node and hash-locked overlay'
& $Python (Join-Path $ops 'comfy_speech_runtime.py') --stage --resolution $Resolution --authorize-staging $Authorization --receipt-dir $ReceiptDir 2>&1 | ForEach-Object { Log "$_" }
if ($LASTEXITCODE -ne 0) { Log "STOPPED: runtime staging failed. Receipt: $receipt"; exit 1 }
Log ''
Log 'Staged. Next, when art can pause for about 20 minutes: SpeechGen-3-BenchmarkWindow.ps1'
Log "Receipt: $receipt"
