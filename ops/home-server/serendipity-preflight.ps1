# Read-only Serendipity host inventory. Windows PowerShell 5.1 compatible.
# Never invoke pm2 (it can launch a daemon), read dump contents, or open audio.
[CmdletBinding()]
param(
    [ValidateRange(1, 65535)]
    [int]$VoicePort = 4173
)

$ErrorActionPreference = 'Stop'

function Get-PidObservation([string]$Home, [string]$Name) {
    $pidDir = Join-Path $Home 'pids'
    try {
        if (-not (Test-Path -LiteralPath $pidDir -PathType Container)) {
            return [ordered]@{ name = $Name; state = 'unknown'; candidates = @() }
        }
        $files = @(Get-ChildItem -LiteralPath $pidDir -Filter "$Name-*.pid" -File)
        $candidates = @(
            foreach ($file in $files) {
                $number = 0
                $value = (Get-Content -LiteralPath $file.FullName -TotalCount 1).Trim()
                if ([int]::TryParse($value, [ref]$number) -and $number -gt 0) {
                    $proc = Get-Process -Id $number -ErrorAction SilentlyContinue
                    [ordered]@{
                        pid = $number
                        processExists = ($null -ne $proc)
                        processName = $(if ($proc) { $proc.ProcessName } else { $null })
                    }
                }
            }
        )
        return [ordered]@{
            name = $Name
            state = $(if ($candidates.Count) { 'pid-file-observed' } else { 'unknown' })
            candidates = $candidates
        }
    } catch {
        return [ordered]@{ name = $Name; state = 'unknown'; candidates = @() }
    }
}

$homes = @()
if ($env:PM2_HOME) { $homes += $env:PM2_HOME }
$homes += (Join-Path $env:USERPROFILE '.pm2')
$homes += (Join-Path $env:ProgramData 'pm2\home')
$homes = @($homes | Select-Object -Unique)
$names = @('serendipity-voice', 'serendipity-tunnel', 'kr-relay', 'kr-download', 'kr-ollama', 'comfyui')
$pm2Observations = @(
    foreach ($home in $homes) {
        if (Test-Path -LiteralPath $home -PathType Container) {
            [ordered]@{
                homeKind = $(if ($home -eq (Join-Path $env:ProgramData 'pm2\home')) {
                    'shared-service'
                } elseif ($home -eq (Join-Path $env:USERPROFILE '.pm2')) {
                    'user'
                } else { 'configured' })
                savedListPresent = (Test-Path -LiteralPath (Join-Path $home 'dump.pm2') -PathType Leaf)
                apps = @($names | ForEach-Object { Get-PidObservation $home $_ })
            }
        }
    }
)

$portState = 'unknown'
$listeners = @()
try {
    # Enumerate then filter so an absent listener is not a cmdlet error.
    $listeners = @(Get-NetTCPConnection -State Listen -ErrorAction Stop |
        Where-Object { $_.LocalPort -eq $VoicePort } |
        ForEach-Object {
            $loopback = $false
            $address = $null
            if ([Net.IPAddress]::TryParse($_.LocalAddress, [ref]$address)) {
                $loopback = [Net.IPAddress]::IsLoopback($address)
            }
            [ordered]@{ pid = $_.OwningProcess; loopback = $loopback }
        })
    $portState = if ($listeners.Count -eq 0) { 'not-listening' } elseif (
        @($listeners | Where-Object { -not $_.loopback }).Count -gt 0
    ) { 'non-loopback-present' } else { 'loopback-only' }
} catch {}

$audioCount = $null
try {
    $audioCount = @(Get-PnpDevice -Class AudioEndpoint -PresentOnly -ErrorAction Stop).Count
} catch {}

$dFree = $null
try {
    $dFree = [math]::Round((Get-PSDrive -Name D -ErrorAction Stop).Free / 1GB, 2)
} catch {}

$startupState = 'unknown'
try {
    $task = Get-ScheduledTask -TaskName 'PM2 Resurrect' -ErrorAction Stop
    $startupState = [string]$task.State
} catch {}

[ordered]@{
    schemaVersion = 1
    capturedAt = [DateTime]::UtcNow.ToString('o')
    session = $(if ($env:SESSIONNAME -eq 'Console') { 'console' } elseif (
        $env:SESSIONNAME -like 'RDP-Tcp*'
    ) { 'remote-interactive' } else { 'unknown-or-noninteractive' })
    nodeAvailable = ($null -ne (Get-Command node -ErrorAction SilentlyContinue))
    pm2Available = ($null -ne (Get-Command pm2 -ErrorAction SilentlyContinue))
    pm2Homes = $pm2Observations
    logonTaskState = $startupState
    voicePort = $VoicePort
    voicePortState = $portState
    listeners = $listeners
    audioEndpointCount = $audioCount
    dFreeGiB = $dFree
    microphoneCaptureTested = $false
} | ConvertTo-Json -Depth 8
