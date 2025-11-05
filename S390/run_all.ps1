# PowerShell entrypoint to run both Project A and B tests and create report
Set-Location -Path $PSScriptRoot
# Run Project A
Set-Location -Path .\Project_A_Incompatible
python -m pip install -r requirements.txt
python -m playwright install
python .\tests\test_pre_compat.py
Copy-Item -Path .\logs\results_pre.json -Destination ..\results\results_pre.json -Force

# Run Project B
Set-Location -Path ..\Project_B_Fixed
python -m pip install -r requirements.txt
python -m playwright install
python .\tests\test_post_compat.py
Copy-Item -Path .\logs\results_post.json -Destination ..\results\results_post.json -Force

# Generate report
Set-Location -Path ..\utilities
python generate_report.py ..\results\results_pre.json ..\results\results_post.json ..\compare_report.md
Write-Host "All tests finished. Compare report at compare_report.md"
