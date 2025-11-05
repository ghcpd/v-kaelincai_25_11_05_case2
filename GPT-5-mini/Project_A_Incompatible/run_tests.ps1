Write-Host "Starting Project A static server and running tests"
$srv = Start-Process -NoNewWindow -PassThru -FilePath python -ArgumentList "server/server.py"
Start-Sleep -Seconds 1
try {
    python -m pytest -q tests/test_pre_compat.py
} finally {
    Write-Host "Stopping server"
    Stop-Process -Id $srv.Id -Force
}
