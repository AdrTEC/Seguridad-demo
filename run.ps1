# run.ps1 - Lanza el vault y la demo de rotación (Windows / PowerShell).
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
python vault/run_demo.py
