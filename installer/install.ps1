
# CELLS Installer - Windows

$ErrorActionPreference = "Stop"

# Configuration
$SourceDir = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$InstallDir = Join-Path $env:LOCALAPPDATA "cells"
$BinDir = Join-Path $env:LOCALAPPDATA "Programs\cells"

Write-Host "========================="
Write-Host "     CELLS Installer"
Write-Host "========================="

# Check dependencies
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Error: Python is not installed."
    exit 1
}

# Check project files
if (-not (Test-Path "$SourceDir\pyproject.toml") -or
    -not (Test-Path "$SourceDir\src\cells")) {
    Write-Host "Error: CELLS source files were not found."
    exit 1
}

# Prepare directories
New-Item -ItemType Directory -Force -Path $BinDir | Out-Null

# Copy project
Write-Host "Installing CELLS..."

if (Test-Path $InstallDir) {
    Remove-Item $InstallDir -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null

Copy-Item "$SourceDir\src\cells" $InstallDir -Recurse
Copy-Item "$SourceDir\pyproject.toml" $InstallDir

# Create virtual environment
Write-Host "Creating virtual environment..."

python -m venv "$InstallDir\.venv"

# Install dependencies and project
Write-Host "Installing dependencies..."

& "$InstallDir\.venv\Scripts\python.exe" -m pip install "$InstallDir"

# Create terminal command
Write-Host "Creating terminal command..."

$Launcher = Join-Path $BinDir "cells.cmd"

@"
@echo off
"$InstallDir\.venv\Scripts\cells.exe" %*
"@ | Set-Content -Path $Launcher -Encoding ASCII

# Add launcher directory to user PATH if necessary
$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")

if (($UserPath -split ";") -notcontains $BinDir) {
    $NewPath = if ([string]::IsNullOrEmpty($UserPath)) {
        $BinDir
    } else {
        "$UserPath;$BinDir"
    }

    [Environment]::SetEnvironmentVariable("Path", $NewPath, "User")
}

Write-Host "========================="
Write-Host "   CELLS installed!"
Write-Host "========================="

Write-Host "Run with: cells"
Write-Host "Restart your terminal if the command is not found."
