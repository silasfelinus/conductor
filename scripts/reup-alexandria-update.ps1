# The enrolled SSH account must ForceCommand the no-argument server dispatcher.
# No command text, stdin, agent, local commands, forwarding or PTY is sent.
function Invoke-ReupAlexandriaUpdate([switch]$Preview) {
    $names = @{ 'kind-robots' = 'Kind Robots'; 'rainbow-butterflies' = 'Rainbow Butterflies' }
    if ($Preview) {
        Write-Host 'Would request one fixed two-site update through the pre-enrolled pinned Alexandria connection.'
        return
    }
    $config = Join-Path $HOME '.ssh/reup-alexandria.conf'
    if (-not (Test-Path -LiteralPath $config -PathType Leaf)) {
        Write-Warning 'No restricted Alexandria update enrollment found. No upgrade was requested.'
        $names.Values
        return
    }
    try {
        $raw = & ssh -F $config -n -T -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ForwardAgent=no -o ClearAllForwardings=yes -o PermitLocalCommand=no -o ConnectionAttempts=1 -o ConnectTimeout=8 -o ServerAliveInterval=10 -o ServerAliveCountMax=3 alexandria-reup 2>$null
        $status = $LASTEXITCODE
        $text = ($raw -join "`n")
        if (($status -notin 0,1) -or $text.Length -gt 4096) { throw 'No valid receipt' }
        $receipt = ConvertFrom-Json -InputObject $text -ErrorAction Stop
        if ($receipt.protocol -ne 'alexandria-reup-v1' -or @($receipt.sites).Count -ne 2) { throw 'Bad receipt' }
        $seen = @{}
        foreach ($site in $receipt.sites) {
            if ($site.site -isnot [string] -or -not $names.ContainsKey($site.site) -or $seen.ContainsKey($site.site)) { throw 'Bad or duplicate site receipt' }
            if ($site.status -notin 'verified','updated','blocked','rolled-back','recovery-unverified') { throw 'Bad site status' }
            if ($site.status -in 'verified','updated') {
                $image = if ($site.site -eq 'kind-robots') { 'kind_robots' } else { 'rainbowbutterflies' }
                if ($site.commit -isnot [string] -or $site.commit -cnotmatch '^[a-f0-9]{40}$' -or
                    $site.image -isnot [string] -or $site.image -cnotmatch ('^ghcr\.io/silasfelinus/' + $image + '@sha256:[a-f0-9]{64}$')) { throw 'No verified release' }
            }
            $seen[$site.site] = $site
        }
        if (($status -eq 0) -ne (@($receipt.sites | Where-Object { $_.status -notin 'verified','updated' }).Count -eq 0)) { throw 'Receipt disagrees with updater' }
        foreach ($key in @('kind-robots','rainbow-butterflies')) {
            $site = $seen[$key]
            if ($site.status -in 'verified','updated') { Write-Host "$($names[$key]): $($site.status) at $($site.commit.Substring(0,12))." }
            else { Write-Warning "$($names[$key]): $($site.status)."; $names[$key] }
        }
    } catch {
        Write-Warning 'No valid Alexandria update receipt. Check the host before retrying; the request may have reached it.'
        $names.Values
    }
}
