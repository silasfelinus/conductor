$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'lib/ComfyLiveness.ps1')

function Assert-Decision($expected, $state, $enginePid, $listenerPid, $progress, $seconds) {
    $actual = Get-ComfyLivenessDecision -State $state -EnginePid $enginePid `
        -ListenerPid $listenerPid -MadeProgress $progress -NowSeconds $seconds
    if ($actual -ne $expected) {
        throw "At $seconds, expected $expected, got $actual"
    }
}

$state = @{}
# An already-running engine with a listener and real activity is busy.
Assert-Decision 'busy' $state 19804 19804 $true 1000
Assert-Decision 'check-again' $state 19804 19804 $false 1300
Assert-Decision 'busy' $state 19804 19804 $true 1600
Assert-Decision 'check-again' $state 19804 19804 $false 1900
Assert-Decision 'stalled' $state 19804 19804 $false 2200
# A good HTTP response clears the outstanding stall and blackout limit.
Clear-ComfyLivenessState $state
Assert-Decision 'check-again' $state 19804 19804 $false 2500
# A different supervised PID never inherits a stale miss.
Assert-Decision 'check-again' $state 21260 21260 $false 2800
Assert-Decision 'no-owned-listener' $state 21260 19804 $true 2801
Assert-Decision 'no-owned-listener' $state 21260 0 $true 2802
Assert-Decision 'no-owned-listener' $state 0 0 $true 2803
if ($state.Count -ne 0) { throw 'Unowned or missing listener retained transient state' }
# Sleeping / missing watchdog ticks are not consecutive stall observations.
Assert-Decision 'check-again' $state 19804 19804 $false 4000
Assert-Decision 'check-again' $state 19804 19804 $false 4800
Clear-ComfyLivenessState $state
# Incidental CPU or disk traffic cannot defer recovery indefinitely.
for ($second = 5000; $second -lt 6800; $second += 300) {
    Assert-Decision 'busy' $state 19804 19804 $true $second
}
Assert-Decision 'blackout-limit' $state 19804 19804 $true 6800

Write-Host 'ComfyUI watchdog decisions passed: busy, stalled, recovered, owner changed/gone, missed tick, bounded blackout.'
