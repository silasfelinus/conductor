<#
serendipity t-027 step 1: read-only speech readiness check on Ferngrotto.

Lists speech model snapshots already in the known roots (no hashing, no
network) and asks pip, inside the verified text venv, which packages the
pinned QwenTTS node would add when every installed version is held fixed.
pip reads index metadata from the network; nothing is installed, no engine
starts, live ComfyUI, PM2 and the GPU are untouched.

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\SpeechGen-1-CheckDependencies.ps1

If pip reports a conflict on one package (for example transformers), rerun
with -AllowUpgrade transformers so only the speech overlay carries the newer
copy. torch, torchvision and numpy are always shared and never shadowed.
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  [string[]]$AllowUpgrade = @(),
  [string]$ReceiptDir = 'D:\speech-receipts'
)
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$receipt = Join-Path $ReceiptDir "t027-check-$stamp.txt"
function Log([string]$text) { Add-Content -Path $receipt -Value $text; Write-Host $text }

git -C $Conductor pull --ff-only origin main 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host 'Conductor checkout did not fast-forward; inspect it first.'; exit 1 }

Log "== t-027 speech check $stamp"
Log '-- speech model snapshots in known roots (read-only)'
& $Python (Join-Path $ops 'stage_comfy_speech_models.py') --inventory 2>&1 | ForEach-Object { Log "$_" }

Log '-- QwenTTS dependencies against the text venv (dry run, nothing installed)'
$extra = @()
foreach ($name in $AllowUpgrade) { $extra += @('--allow-upgrade', $name) }
& $Python (Join-Path $ops 'comfy_speech_runtime.py') --check-dependencies --receipt-dir $ReceiptDir @extra 2>&1 | ForEach-Object { Log "$_" }
$code = $LASTEXITCODE
Log ''
if ($code -eq 0) {
  Log 'Compatible. Next: SpeechGen-2-Stage.ps1 -Resolution <the "resolution" name above>'
} else {
  Log 'Not compatible as resolved; see "conflict" above. Nothing was changed.'
}
Log "Receipt: $receipt"
exit $code
