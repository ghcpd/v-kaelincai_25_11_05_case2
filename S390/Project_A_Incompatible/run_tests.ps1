# PowerShell script to run Project A tests
Set-Location -Path $PSScriptRoot
python -m pip install -r requirements.txt
python -m playwright install
python tests/test_pre_compat.py
Write-Host "Project A tests complete. Results in logs/results_pre.json"