@echo off
REM Setup script for Project B (Post-Fix/Fixed)
REM Installs dependencies and prepares test environment

echo ========================================
echo Project B Setup (Post-Fix/Fixed)
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    exit /b 1
)

echo.
echo [*] Installing Python dependencies...
python -m pip install -q -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    exit /b 1
)

echo [+] Installing Playwright browsers...
python -m playwright install chromium webkit firefox
if errorlevel 1 (
    echo WARNING: Some browsers could not be installed
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run tests: python tests/test_post_compat.py
echo.
