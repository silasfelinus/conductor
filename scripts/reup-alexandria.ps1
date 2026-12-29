# Read-only Alexandria checks. Reup has no registered cross-host mutator.
function Get-ReupMainCommit([string]$Repository) {
    $reply = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repository/commits/main" -Method Get -TimeoutSec 15 -MaximumRedirection 0 -ErrorAction Stop
    if ($reply.sha -isnot [string] -or $reply.sha -notmatch '^[a-f0-9]{40}$') { throw 'Authoritative main unavailable' }
    return $reply.sha
}

function Get-ReupPublishedCommit([string]$Repository) {
    # A passing PR workflow is intentionally no-push in both repositories.
    $reply = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repository/actions/workflows/publish-container.yml/runs?branch=main&status=success&per_page=12" -Method Get -TimeoutSec 15 -MaximumRedirection 0 -ErrorAction Stop
    foreach ($run in $reply.workflow_runs) {
        if ($run.head_branch -eq 'main' -and $run.conclusion -eq 'success' -and
            ($run.event -eq 'push' -or $run.event -eq 'workflow_dispatch') -and $run.head_sha -match '^[a-f0-9]{40}$') { return $run.head_sha }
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
            try {
                $wanted = Get-ReupMainCommit $site.Repo
                $published = Get-ReupPublishedCommit $site.Repo
            } catch {
                Write-Warning "${name}: healthy and serves $($running.Substring(0,12)), but public publishing metadata could not be verified. No deployment was triggered."
                $name
                continue
            }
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
