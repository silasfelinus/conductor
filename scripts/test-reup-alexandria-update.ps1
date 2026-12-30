param([string]$Scenario)
$ErrorActionPreference='Stop'
if ($Scenario) {
    function Test-Path {
        param($LiteralPath,$PathType)
        if ($Scenario -eq 'Preview') { throw 'Preview tried enrollment' }
        return $Scenario -ne 'MissingEnrollment'
    }
    function ssh {
        if ($Scenario -in 'Preview','MissingEnrollment') { throw 'Should not contact a host' }
        if ($args[-1] -ne 'alexandria-reup' -or $args -notcontains '-n' -or $args -notcontains '-T' -or $args -notcontains 'StrictHostKeyChecking=yes' -or $args -notcontains 'ClearAllForwardings=yes') { throw 'Not a fixed no-input request' }
        $commit='a'*40; $digest='b'*64
        $kr=@{site='kind-robots';status='verified';commit=$commit;image="ghcr.io/silasfelinus/kind_robots@sha256:$digest"}
        $rb=@{site='rainbow-butterflies';status='updated';commit=$commit;image="ghcr.io/silasfelinus/rainbowbutterflies@sha256:$digest"}
        $global:LASTEXITCODE=0
        if ($Scenario -eq 'Rollback') { $rb.status='rolled-back'; $global:LASTEXITCODE=1 }
        if ($Scenario -eq 'WrongImage') { $rb.image=$kr.image }
        if ($Scenario -eq 'Duplicate') { $rb.site=$kr.site }
        @{protocol='alexandria-reup-v1';sites=@($kr,$rb)} | ConvertTo-Json -Compress -Depth 4
    }
    $call = @{AlexandriaOnly=$true;UpdateAlexandria=$true;Preview=($Scenario -eq 'Preview')}
    . (Join-Path $PSScriptRoot 'reup.ps1') @call
    exit $LASTEXITCODE
}
$engine=(Get-Process -Id $PID).Path
foreach($check in @(@('Preview',0,'Would request one fixed'),@('MissingEnrollment',1,'No restricted Alexandria update enrollment'),@('Healthy',0,'Rainbow Butterflies: updated'),@('Rollback',1,'Rainbow Butterflies: rolled-back'),@('WrongImage',1,'No valid Alexandria update receipt'),@('Duplicate',1,'No valid Alexandria update receipt'))) {
    $result=& $engine -NoProfile -File $PSCommandPath -Scenario $check[0] | Out-String
    if ($LASTEXITCODE -ne $check[1] -or $result -notmatch $check[2]) { throw "Unexpected $($check[0]): $result" }
    Write-Host "PASS $($check[0])"
}
