# Start the local portable PostgreSQL 16 server if it is not already running.
# Usage:
#   powershell -ExecutionPolicy Bypass -File .\start-postgres.ps1

[CmdletBinding()]
param(
    [int]$Port = 5432,
    [string]$Database = 'clapp',
    [int]$TimeoutSec = 30
)

$ErrorActionPreference = 'Stop'

$workspaceRoot = $PSScriptRoot
$backendRoot = Join-Path $workspaceRoot 'ClappN'
$privateRoot = Join-Path $backendRoot '.local-private'
$pgBin = Join-Path $privateRoot 'pgsql-extract\pgsql\bin'
$pgCtl = Join-Path $pgBin 'pg_ctl.exe'
$psql = Join-Path $pgBin 'psql.exe'
$dataDir = Join-Path $privateRoot 'pgsql-data'
$logFile = Join-Path $privateRoot 'pgsql.log'

function Assert-Path {
    param(
        [Parameter(Mandatory)][string]$Path,
        [Parameter(Mandatory)][string]$Label
    )
    if (-not (Test-Path -LiteralPath $Path)) {
        throw "$Label not found: $Path"
    }
}

function Get-PgCtlStatus {
    $output = & $pgCtl -D $dataDir status 2>&1 | Out-String
    return @{
        Code = $LASTEXITCODE
        Text = $output.Trim()
    }
}

function Test-PortListening {
    $listeners = @(Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)
    return $listeners.Count -gt 0
}

function Test-DatabaseReady {
    $result = & $psql -h 127.0.0.1 -p $Port -U postgres -d $Database -v ON_ERROR_STOP=1 -tAc 'SELECT 1' 2>&1
    if ($LASTEXITCODE -ne 0) {
        return $false
    }
    return (($result | Out-String).Trim() -eq '1')
}

function Show-LogTail {
    if (Test-Path -LiteralPath $logFile) {
        Write-Host "Last lines from $logFile"
        Get-Content -LiteralPath $logFile -Tail 20
    }
}

Assert-Path -Path $pgCtl -Label 'pg_ctl'
Assert-Path -Path $psql -Label 'psql'
Assert-Path -Path $dataDir -Label 'PostgreSQL data directory'

$status = Get-PgCtlStatus
if ($status.Code -eq 0) {
    if (Test-DatabaseReady) {
        Write-Host "PostgreSQL is already running on port $Port. Database '$Database' is reachable."
        exit 0
    }
    throw "PostgreSQL reports it is running, but database '$Database' did not answer on 127.0.0.1:$Port."
}

if (Test-PortListening) {
    throw "Port $Port is already in use, and this portable PostgreSQL data directory is not running. Free the port, then run this script again."
}

Write-Host "PostgreSQL is not running. Starting the portable server..."
& $pgCtl -D $dataDir -l $logFile -w -t $TimeoutSec start
if ($LASTEXITCODE -ne 0) {
    Show-LogTail
    throw "pg_ctl start failed with exit code $LASTEXITCODE."
}

$deadline = (Get-Date).AddSeconds($TimeoutSec)
do {
    if ((Get-PgCtlStatus).Code -eq 0 -and (Test-DatabaseReady)) {
        Write-Host "PostgreSQL started. Database '$Database' is reachable on 127.0.0.1:$Port."
        Write-Host "Log: $logFile"
        exit 0
    }
    Start-Sleep -Milliseconds 500
} while ((Get-Date) -lt $deadline)

Show-LogTail
throw "PostgreSQL did not become ready within $TimeoutSec seconds."
