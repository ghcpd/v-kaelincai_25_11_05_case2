# PowerShell script to run Project B tests
Set-Location -Path $PSScriptRoot
python -m pip install -r requirements.txt
python -m playwright install
python tests/test_post_compat.py
Write-Host "Project B tests complete. Results in logs/results_post.json"