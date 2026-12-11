<#
text-generation t-010: read-only art-only baseline on Ferngrotto (~35 minutes).

Run during ORDINARY art operation: no LoRA training, no Ollama/text inference,
no Comfy restart or history clear while it runs. It never submits, pauses,
unloads or restarts anything and prints aggregate JSON only (no secrets,
prompts or file paths). Paste the receipt file it names back to the agent.

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\TextGen-1-ObserveBaseline.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [int]$Minutes = 30,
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
$receipt = Join-Path $ReceiptDir "t010-baseline-$stamp.txt"

function Section([string]$title) { "`n===== $title =====" | Tee-Object -FilePath $receipt -Append }
function Run([string]$title, [scriptblock]$block) {
  Section $title
  try { & $block 2>&1 | ForEach-Object { "$_" } | Out-String | Tee-Object -FilePath $receipt -Append }
  catch { "FAILED: $($_.Exception.Message)" | Tee-Object -FilePath $receipt -Append }
}

Run 'update conductor checkout (fast-forward only)' {
  git -C $Conductor pull --ff-only origin main
  git -C $Conductor log --oneline -1
}
Run 'window (local and UTC)' { Get-Date -Format o; (Get-Date).ToUniversalTime().ToString('o') }
Run 'GPU' { nvidia-smi --query-gpu=name,driver_version,memory.total,memory.used,utilization.gpu --format=csv }
Run 'disk' { Get-PSDrive C, D | Select-Object Name, @{n='FreeGiB';e={[math]::Round($_.Free / 1GB, 2)}} | Format-Table }
Run 'pm2 services' { pm2 ls }
Run 'ollama loaded models (should be empty)' { & 'D:\ollama\ollama.exe' ps }
Run 'comfy text preflight (file presence only)' { & $Python (Join-Path $ops 'comfy_text_preflight.py') }
Run "same-window passive observation ($Minutes min)" {
  & $Python (Join-Path $ops 'observe_art_baseline.py') --minutes $Minutes --interval 15
}
Run 'comfy history baseline (last hour)' {
  & $Python (Join-Path $ops 'text_benchmark_baseline.py') --hours 1
}
Run 'ollama loaded models after window' { & 'D:\ollama\ollama.exe' ps }

Write-Host "`nReceipt: $receipt"
Write-Host 'Also tell the agent whether any LoRA training or text inference ran during the window.'
