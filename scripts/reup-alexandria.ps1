# Read-only Alexandria checks. Reup has no registered cross-host mutator.
function Get-ReupMainCommit([string]$Repository) {
    $row = & git ls-remote --exit-code $Repository refs/heads/main 2>$null
    if ($LASTEXITCODE -ne 0 -or "$row" -notmatch '^([a-f0-9]{40})\s+refs/heads/main$') { throw 'Authoritative main unavailable' }
    return $Matches[1]
}

function Get-ReupPublishedCommit([string]$Repository) {
    # A passing PR workflow is intentionally no-push in both repositories.
    $json = & gh run list --repo $Repository --workflow publish-container.yml --branch main --status success --limit 12 --json event,headSha 2>$null
    if ($LASTEXITCODE -ne 0) { throw 'Publisher status unavailable' }
    $runs = $json | Out-String | ConvertFrom-Json
    foreach ($run in $runs) {
        if (($run.event -eq 'push' -or $run.event -eq 'workflow_dispatch') -and $run.headSha -match '^[a-f0-9]{40}$') { return $run.headSha }
    }
    throw 'No successful main publishing run'
}

function Test-ReupAlexandria([switch]$Preview) {
    $sites = @(
        @{ Name = 'Kind Robots'; Repo = 'silasfelinus/kind_robots'; Version = 'https://kindrobots.org/api/version'; Health = 'https://kindrobots.org/api/health/database' },
        @{ Name = 'Rainbow Butterflies'; Repo = 'silasfelinus/rainbowbutterflies'; Version = 'https://rainbowbutterflies.org/api/health' }
    )
    foreach ($site in $sites) {
        $name = $site.Name
        if ($Preview) {
            Write-Host "Would check ${name}: authoritative main, main image publisher, served build, and health. No Alexandria deployment trigger is configured."
            continue
        }
        try {
            $wanted = Get-ReupMainCommit ("https://github.com/" + $site.Repo + ".git")
            $published = Get-ReupPublishedCommit $site.Repo
            $reply = Invoke-RestMethod -Uri $site.Version -Method Get -TimeoutSec 15 -MaximumRedirection 0 -ErrorAction Stop
            if ($site.Health) {
                if ($reply.success -ne $true) { throw 'Invalid version response' }
                $running = $reply.data.commit
                $null = Invoke-WebRequest -Uri $site.Health -Method Get -TimeoutSec 15 -MaximumRedirection 0 -UseBasicParsing -ErrorAction Stop
            } else {
                if ($reply.ok -ne $true -or $reply.service -ne 'rainbow-butterflies') { throw 'Invalid health response' }
                $running = $reply.commit
            }
            if ($running -isnot [string] -or $running -notmatch '^[a-f0-9]{40}$') { throw 'No full served commit' }
            if ($published -ne $wanted) {
                Write-Warning "${name}: verified health and served $($running.Substring(0,12)), but main $($wanted.Substring(0,12)) is not confirmed published (latest successful publisher: $($published.Substring(0,12))). No deployment was triggered."
                $name
            } elseif ($running -ne $published) {
                Write-Warning "${name}: healthy but serves $($running.Substring(0,12)); published main is $($published.Substring(0,12)). Reup did not trigger a deployment."
                $name
            } else {
                Write-Host "${name}: healthy, verified at $($running.Substring(0,12)); no deployment was triggered."
            }
        } catch {
            # A version/probe response or external exception may carry deployment internals.
            Write-Warning "${name}: could not verify the current healthy main build. Reup did not trigger a deployment."
            $name
        }
    }
}
