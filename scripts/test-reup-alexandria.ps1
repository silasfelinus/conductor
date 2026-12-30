param([string]$Scenario)
$ErrorActionPreference = 'Stop'
if ($Scenario) {
    $main = 'a' * 40
    $older = 'b' * 40
    function Invoke-RestMethod {
        param($Uri,$Method,$TimeoutSec,$MaximumRedirection,$ErrorAction)
        if ($Scenario -eq 'Preview') { throw 'Preview attempted HTTP' }
        if ($Uri -like 'https://api.github.com/*') {
            if ($Scenario -eq 'PublisherUnavailable') { throw 'rate limited fixture' }
            if ($Uri -like '*/commits/main') { return @{sha=$main} }
            if ($Uri -like '*/actions/workflows/publish-container.yml/runs?*') {
                $sha = if ($Scenario -eq 'Unpublished' -and $Uri -like '*/rainbowbutterflies/*') { $older } else { $main }
                return @{workflow_runs=@(
                    @{event='pull_request';head_sha=$older;head_branch='main';conclusion='success'},
                    @{event='push';head_sha=$sha;head_branch='main';conclusion='success'}
                )}
            }
        }
        if ($Uri -eq 'https://kindrobots.org/api/version') { return @{success=$true;data=@{commit=$main}} }
        if ($Uri -eq 'https://rainbowbutterflies.org/api/health') {
            $sha = if ($Scenario -eq 'RainbowStale') { $older } else { $main }
            return @{ok=$true;service='rainbow-butterflies';commit=$sha}
        }
        throw 'Unexpected version URL'
    }
    function Invoke-WebRequest {
        param($Uri,$Method,$TimeoutSec,$MaximumRedirection,$ErrorAction,[switch]$UseBasicParsing)
        if ($Scenario -eq 'Preview' -or $Uri -ne 'https://kindrobots.org/api/health/database') { throw 'Unexpected health call' }
        if ($Scenario -eq 'Unhealthy') { throw 'fixture health failure; no diagnostic should contain this' }
        @{StatusCode=200}
    }
    $fixture = @{AlexandriaOnly=$true; Preview=($Scenario -eq 'Preview')}
    . (Join-Path $PSScriptRoot 'reup.ps1') @fixture
    exit $LASTEXITCODE
}
$engine = (Get-Process -Id $PID).Path
foreach ($case in @(
    @('Preview',0,'Would check Kind Robots.*Would check Rainbow Butterflies'),
    @('Healthy',0,'Kind Robots: healthy, verified.*Rainbow Butterflies: healthy, verified'),
    @('RainbowStale',1,'Kind Robots: healthy, verified.*Rainbow Butterflies: healthy but serves.*Incomplete: Rainbow Butterflies'),
    @('Unpublished',1,'Rainbow Butterflies: verified health.*not confirmed published.*Incomplete: Rainbow Butterflies'),
    @('PublisherUnavailable',1,'Kind Robots: healthy and serves.*metadata could not be verified.*Rainbow Butterflies: healthy and serves.*metadata could not be verified.*Incomplete: Kind Robots, Rainbow Butterflies'),
    @('Unhealthy',1,'Kind Robots: could not verify.*Rainbow Butterflies: healthy, verified.*Incomplete: Kind Robots')
)) {
    $result = & $engine -NoProfile -File $PSCommandPath -Scenario $case[0] | Out-String
    if ($LASTEXITCODE -ne $case[1] -or $result -notmatch ('(?s)' + $case[2]) -or $result -match 'fixture health failure') {
        throw "Unexpected result for $($case[0]): $result"
    }
    Write-Host "PASS $($case[0])"
}
