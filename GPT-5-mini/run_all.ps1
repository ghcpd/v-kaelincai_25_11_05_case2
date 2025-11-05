Write-Host "Running full experiment: Project A then Project B"
Write-Host "Ensure Playwright browsers are installed and Python env is active"

Push-Location Project_A_Incompatible
Start-Process -NoNewWindow -PassThru -FilePath python -ArgumentList "server/server.py" | ForEach-Object { $srvA = $_ }
Start-Sleep -Seconds 1
try {
    python -m pytest -q tests/test_pre_compat.py
} finally {
    Stop-Process -Id $srvA.Id -Force -ErrorAction SilentlyContinue
}
Pop-Location

Push-Location Project_B_Fixed
Start-Process -NoNewWindow -PassThru -FilePath python -ArgumentList "server/server.py" | ForEach-Object { $srvB = $_ }
Start-Sleep -Seconds 1
try {
    python -m pytest -q tests/test_post_compat.py
} finally {
    Stop-Process -Id $srvB.Id -Force -ErrorAction SilentlyContinue
}
Pop-Location

Write-Host "Generating comparison report"
python compare_reports.py
