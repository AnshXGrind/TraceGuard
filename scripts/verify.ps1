# TraceGuard local quality gate.
# Creates an isolated virtual environment and runs project checks.

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $Root

Write-Host "`n=== TraceGuard Local Quality Gate ===" -ForegroundColor Cyan

# Verify Python 3.12.
py -3.12 --version

if ($LASTEXITCODE -ne 0) {
    throw "Python 3.12 is required."
}

# Create virtual environment only when it does not exist.
$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path -LiteralPath $VenvPython)) {
    Write-Host "`nCreating local virtual environment..." -ForegroundColor Yellow

    py -3.12 -m venv .venv

    if ($LASTEXITCODE -ne 0) {
        throw "Virtual environment creation failed."
    }
}

if (-not (Test-Path -LiteralPath $VenvPython)) {
    throw "Virtual environment Python executable not found."
}

$Version = & $VenvPython -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"

if ($LASTEXITCODE -ne 0 -or $Version -ne "3.12") {
    throw "The local virtual environment must use Python 3.12."
}

# Install the project and development dependencies.
Write-Host "`nInstalling TraceGuard development dependencies..." -ForegroundColor Yellow

& $VenvPython -m pip install --editable ".[dev]"

if ($LASTEXITCODE -ne 0) {
    throw "Dependency installation failed."
}

# Validate installed package consistency.
Write-Host "`nChecking dependency consistency..." -ForegroundColor Yellow

& $VenvPython -m pip check

if ($LASTEXITCODE -ne 0) {
    throw "pip check failed."
}

# Static linting.
Write-Host "`nRunning Ruff lint..." -ForegroundColor Yellow

& $VenvPython -m ruff check .

if ($LASTEXITCODE -ne 0) {
    throw "Ruff lint checks failed."
}

# Formatting verification.
Write-Host "`nChecking Python formatting..." -ForegroundColor Yellow

& $VenvPython -m ruff format --check .

if ($LASTEXITCODE -ne 0) {
    throw "Ruff formatting checks failed."
}

# Unit and integration tests.
Write-Host "`nRunning pytest..." -ForegroundColor Yellow

& $VenvPython -m pytest -q

if ($LASTEXITCODE -ne 0) {
    throw "Pytest execution failed."
}

# Compilation verification.
Write-Host "`nChecking Python compilation..." -ForegroundColor Yellow

& $VenvPython -m compileall -q src tests

if ($LASTEXITCODE -ne 0) {
    throw "Python compilation failed."
}

Write-Host "`n=== ALL LOCAL QUALITY CHECKS PASSED ===" -ForegroundColor Green
