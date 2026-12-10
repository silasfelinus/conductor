# Read-only smoke check. No inference, environment dump, or PM2 mutation.
$ErrorActionPreference = 'Stop'
$serverPid = (& pm2 pid kr-ollama | Select-Object -Last 1)
if ($LASTEXITCODE -ne 0 -or "$serverPid".Trim() -notmatch '^[1-9][0-9]*$') {
    throw 'kr-ollama has no live PM2 PID'
}
$serverPid = [int]"$serverPid".Trim()
$listeners = @(Get-NetTCPConnection -LocalPort 11434 -State Listen -ErrorAction SilentlyContinue)
if (-not $listeners.Count) { throw 'Ollama has no port 11434 listener' }
foreach ($listener in $listeners) {
    if ($listener.LocalAddress -ne '127.0.0.1' -or $listener.OwningProcess -ne $serverPid) {
        throw 'Ollama listener must be IPv4 loopback and owned by kr-ollama'
    }
}
$process = Get-Process -Id $serverPid
if ($process.Path -ne 'D:\ollama\ollama.exe') {
    throw 'Unexpected Ollama executable'
}
if (-not (Test-Path -LiteralPath 'D:\ollama\models' -PathType Container)) {
    throw 'Local model store missing'
}
$base = 'http://127.0.0.1:11434'
$version = Invoke-RestMethod "$base/api/version" -TimeoutSec 10
$tags = Invoke-RestMethod "$base/api/tags" -TimeoutSec 10
$loaded = Invoke-RestMethod "$base/api/ps" -TimeoutSec 10
[pscustomobject]@{
    Version = $version.version
    ProcessId = $serverPid
    LoopbackOnly = $true
    InstalledModels = @($tags.models | Where-Object { $_ }).Count
    LoadedModels = @($loaded.models | Where-Object { $_ }).Count
    ModelDirectoryExists = $true
} | ConvertTo-Json
