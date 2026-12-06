param([switch]$NoBrowser)
$ErrorActionPreference = 'Stop'
$managerRoot = Split-Path -Parent $PSScriptRoot
$managerUrl = 'http://127.0.0.1:8765'
function Test-Manager {
    try {
        $reply = Invoke-RestMethod -Uri ($managerUrl + '/api/catalog') -TimeoutSec 3
        return ($null -ne $reply.csrf -and $null -ne $reply.assets)
    } catch { return $false }
}
if (-not (Test-Manager)) {
    if (Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue) {
        throw 'Port 8765 is in use by another service. No process was stopped.'
    }
    $managerPython = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
    if (-not (Test-Path -LiteralPath $managerPython)) {
        $managerPython = (Get-Command python.exe -ErrorAction Stop).Source
        if ($managerPython -like '*\WindowsApps\*') { throw 'Install Python 3.10+ before starting the manager.' }
    }
    $managerLogs = Join-Path $managerRoot 'tmp\image-asset-manager'
    New-Item -ItemType Directory -Path $managerLogs -Force | Out-Null
    $managerProcess = Start-Process -FilePath $managerPython -ArgumentList '-B scripts/image_asset_manager.py --port 8765' -WorkingDirectory $managerRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $managerLogs 'server.stdout.log') -RedirectStandardError (Join-Path $managerLogs 'server.stderr.log') -PassThru
    $managerReady = $false
    for ($managerAttempt = 0; $managerAttempt -lt 20; $managerAttempt++) {
        if (Test-Manager) { $managerReady = $true; break }
        if ($managerProcess.HasExited) { break }
        Start-Sleep -Milliseconds 250
    }
    if (-not $managerReady) { throw 'Manager startup failed. See tmp/image-asset-manager/server.stderr.log.' }
    Set-Content -LiteralPath (Join-Path $managerLogs 'server.pid') -Value $managerProcess.Id -Encoding Ascii
}
Write-Output ('Image manager ready: ' + $managerUrl)
if (-not $NoBrowser) { Start-Process $managerUrl }
