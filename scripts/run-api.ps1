# Start the local TraceGuard development API.

$ErrorActionPreference = "Stop"

$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Python = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {
    throw "Virtual environment missing. Run .\scripts\verify.ps1 first."
}

Set-Location $Root

Write-Host "Starting TraceGuard API at http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "API documentation: http://127.0.0.1:8000/docs" -ForegroundColor Cyan

& $Python -m uvicorn traceguard.api.main:app --reload --host 127.0.0.1 --port 8000

if ($LASTEXITCODE -ne 0) {
    throw "TraceGuard API process exited with an error."
}
