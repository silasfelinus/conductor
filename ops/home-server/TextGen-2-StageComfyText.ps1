<#
text-generation t-012: stage and install the ISOLATED ComfyUI text backend on D:.

Touches only D:\comfy-text-benchmark. Never changes live ComfyUI
(D:\comfy\comfy-fast), PM2, Ollama or the GPU; nothing is launched.
Downloads about 0.55 GB of pinned llama.cpp binaries plus the hash-locked wheel
set (torch is several GB). Needs Git and Python 3.13.7 (the py launcher
must find it: winget install --id Python.Python.3.13 --version 3.13.7).
Each step is idempotent where the underlying tool allows; a failed install
leaves a marker and must be inspected, not rerun blindly.

  powershell -ExecutionPolicy Bypass -File D:\code\Conductor\ops\home-server\TextGen-2-StageComfyText.ps1
#>
param(
  [string]$Conductor = 'D:\code\Conductor',
  [string]$Python = 'C:\Python312\python.exe',
  # Newest official PyTorch CUDA build for Windows CPython 3.13 that the
  # 610.88 / CUDA 13.3 driver supports (checked on download.pytorch.org 2026-12-11).
  [string]$Torch = '2.15.0+cu132',
  [string]$ReceiptDir = 'D:\text-generation-receipts'
)
# Continue: Windows PowerShell turns ordinary native stderr (git, pip) into
# terminating errors under Stop. Each step checks its exit code instead.
$ErrorActionPreference = 'Continue'
# UTF-8 so pm2's box-drawing table and Python output are not garbled.
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ops = Join-Path $Conductor 'ops\home-server'
$root = 'D:\comfy-text-benchmark'
New-Item -ItemType Directory -Force -Path $ReceiptDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$receipt = Join-Path $ReceiptDir "t012-stage-$stamp.txt"

function Log([string]$text) { Add-Content -Path $receipt -Value $text; Write-Host $text }
function Native([string]$title, [scriptblock]$block) {
  Log "`n===== $title ====="
  $out = & $block 2>&1 | ForEach-Object { "$_" } | Out-String
  Log $out
  if ($LASTEXITCODE -ne 0) { Log "STOPPED at: $title (exit $LASTEXITCODE). Receipt: $receipt"; exit 1 }
  return $out
}

Native 'update conductor checkout (fast-forward only)' { git -C $Conductor pull --ff-only origin main } | Out-Null

$pyVersion = (& py -3.13 -c "import platform; print(platform.python_version())" 2>$null | Out-String).Trim()
if ($pyVersion -ne '3.13.7') {
  Log "Python 3.13.7 is required for the isolated venv (found: '$pyVersion')."
  Log 'Install it with: winget install --id Python.Python.3.13 --version 3.13.7   then rerun.'
  exit 1
}

if (Test-Path (Join-Path $root 'llama.cpp-b9957\llama-server.exe')) {
  # The stager refuses to overwrite an existing binary directory by design.
  Log "`nSources and binaries already staged; skipping (preflight below re-checks)."
} else {
  Native 'stage pinned sources and llama.cpp binaries' {
    & $Python (Join-Path $ops 'stage_comfy_text.py') --stage
  } | Out-Null
}

$venvPython = Join-Path $root 'venv\Scripts\python.exe'
if (-not (Test-Path $venvPython)) {
  Native 'create dedicated venv' { py -3.13 -m venv (Join-Path $root 'venv') } | Out-Null
}

$existing = Get-ChildItem $root -Directory -Filter 'dependency-resolution-*' -ErrorAction SilentlyContinue |
  Where-Object { Test-Path (Join-Path $_.FullName 'requirements.lock') } |
  Sort-Object LastWriteTime | Select-Object -Last 1
if ($existing) {
  $resolution = $existing.Name
  Log "`nReusing existing resolution $resolution"
} else {
  $out = Native "resolve hash-locked wheel set (torch $Torch)" {
    & $Python (Join-Path $ops 'resolve_comfy_text_dependencies.py') --torch $Torch --resolve
  }
  $resolution = Split-Path -Leaf (($out.Trim() -split "`r?`n")[-1].Trim())
}
Log "Resolution: $resolution"

Native 'stage verified wheelhouse' {
  & $Python (Join-Path $ops 'stage_comfy_text_wheels.py') $resolution --stage
} | Out-Null

if (Test-Path (Join-Path $root 'venv\.kr-comfy-text-install-receipt.json')) {
  Log "`nAlready installed; receipt:"
  Log (Get-Content (Join-Path $root 'venv\.kr-comfy-text-install-receipt.json') -Raw)
} else {
  Native 'install plan (read-only)' {
    & $Python (Join-Path $ops 'install_comfy_text_dependencies.py') $resolution
  } | Out-Null
  Native 'offline hash-locked install into isolated venv' {
    & $Python (Join-Path $ops 'install_comfy_text_dependencies.py') $resolution --install
  } | Out-Null
}

# Informational: preflight exits non-zero until step 3 creates D:\language-models\gguf.
Log "`n===== comfy text preflight (file presence; gguf_directory appears after step 3) ====="
Log ((& $Python (Join-Path $ops 'comfy_text_preflight.py') 2>&1 | ForEach-Object { "$_" }) | Out-String)
Log "`nDONE. Nothing was launched. Receipt: $receipt"
Write-Host "`nReceipt: $receipt"
