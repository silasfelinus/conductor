# Called only after both HTTP probes fail and startup grace has elapsed.
# Port ownership ties grace to the supervised engine, not a stray listener.
function Get-ComfyLivenessDecision {
    param(
        [hashtable]$State,
        [int]$EnginePid,
        [int]$ListenerPid,
        [bool]$MadeProgress,
        [long]$NowSeconds
    )

    if ($EnginePid -le 0 -or $ListenerPid -ne $EnginePid) {
        Clear-ComfyLivenessState $State
        return 'no-owned-listener'
    }

    $epoch = [long]$State['comfy_http_first_miss']
    $lastMiss = [long]$State['comfy_http_last_miss']
    if ($State['comfy_http_pid'] -ne $EnginePid -or $epoch -le 0 -or
        $lastMiss -lt $epoch -or $lastMiss -gt $NowSeconds -or ($NowSeconds - $lastMiss) -gt (12 * 60)) {
        Clear-ComfyLivenessState $State
        $State['comfy_http_pid'] = $EnginePid
        $State['comfy_http_first_miss'] = $NowSeconds
        $epoch = $NowSeconds
    }

    $State['comfy_http_last_miss'] = $NowSeconds

    # Process counters are evidence of activity, not proof a prompt will finish.
    # Bound a continuous HTTP blackout even when incidental activity persists.
    if (($NowSeconds - $epoch) -ge (30 * 60)) { return 'blackout-limit' }

    if ($MadeProgress) {
        $State['comfy_http_stalled_ticks'] = 0
        return 'busy'
    }

    $stalls = 1 + [int]$State['comfy_http_stalled_ticks']
    $State['comfy_http_stalled_ticks'] = $stalls
    if ($stalls -lt 2) { return 'check-again' }
    return 'stalled'
}

function Clear-ComfyLivenessState([hashtable]$State) {
    foreach ($key in @('comfy_http_pid', 'comfy_http_first_miss', 'comfy_http_last_miss', 'comfy_http_stalled_ticks')) {
        $State.Remove($key)
    }
}
