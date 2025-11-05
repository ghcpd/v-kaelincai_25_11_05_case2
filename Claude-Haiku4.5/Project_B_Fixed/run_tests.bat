@echo off
REM run_tests.bat - Execute all tests for Project B (Post-Fix)

setlocal enabledelayedexpansion

echo ========================================
echo PROJECT B TEST RUNNER
echo ========================================
echo.

REM Check setup
if not exist "requirements.txt" (
    echo ERROR: requirements.txt not found
    exit /b 1
)

if not exist "tests\test_post_compat.py" (
    echo ERROR: test_post_compat.py not found
    exit /b 1
)

REM Run tests
echo [*] Starting test suite...
echo.

python tests\test_post_compat.py
set EXIT_CODE=!errorlevel!

echo.
echo ========================================
if !EXIT_CODE! equ 0 (
    echo Test execution completed successfully
) else (
    echo Test execution failed with code !EXIT_CODE!
)
echo ========================================

exit /b !EXIT_CODE!
