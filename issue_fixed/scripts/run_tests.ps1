Param(
    [string]$LogPath = "logs/test_results.txt"
)

# Ensure root directory is on PYTHONPATH for import resolution
$projectRoot = Split-Path -Parent $PSScriptRoot
$env:PYTHONPATH = "$projectRoot" + [System.IO.Path]::PathSeparator + $env:PYTHONPATH

Write-Host "Using PYTHONPATH=$env:PYTHONPATH"

# Run pytest and tee output to log
pytest tests --disable-warnings -q | Tee-Object -FilePath $LogPath
