
$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
Push-Location $ProjectRoot

try {
    uv run sphinx-build -E -W -b html docs docs/_build/html

    if ($LASTEXITCODE -ne 0) {
        throw "Documentation build failed."
    }

    Write-Host "Documentation built successfully."
}
finally {
    Pop-Location
}
