$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python 3.10 x64 is required. Install it from python.org and enable the py launcher."
}

py -3.10 -m venv .venv
$Python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
& $Python -m pip install --upgrade pip wheel setuptools
& $Python -m pip install torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cpu
& $Python -m pip install -r requirements.txt
& $Python -m pip install pyinstaller==6.11.1
& $Python -m PyInstaller --noconfirm --clean AtlasAssistant.spec

Write-Host "Build completed: $PSScriptRoot\dist\AtlasAssistant\AtlasAssistant.exe" -ForegroundColor Green
Write-Host "To create the single-file installer, install Inno Setup and run: iscc installer\AtlasAssistant.iss"
