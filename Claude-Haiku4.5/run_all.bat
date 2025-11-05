@echo off
REM run_all.bat - Master script to run both Project A and Project B tests

setlocal enabledelayedexpansion

cd /d %~dp0

echo ============================================================
echo COMPREHENSIVE COMPATIBILITY TEST SUITE
echo ============================================================
echo.
echo Evaluating Pre-Fix vs Post-Fix Implementation
echo Test Timestamp: %date% %time%
echo.

REM Create results directory
if not exist "results" mkdir results

REM Test Project A
echo ============================================================
echo [PHASE 1] Running Project A (Pre-Fix/Incompatible) Tests
echo ============================================================
echo.

cd Project_A_Incompatible

if not exist "requirements.txt" (
    echo ERROR: Project A requirements.txt not found
    exit /b 1
)

REM Setup if needed
if not exist ".setup_done" (
    echo [*] Setting up Project A...
    call setup.bat
    if errorlevel 1 (
        echo ERROR: Project A setup failed
        exit /b 1
    )
    type nul > .setup_done
)

echo [*] Running Project A tests...
python tests\test_pre_compat.py
if errorlevel 1 (
    echo WARNING: Project A tests completed with errors
)

cd ..

echo.
echo ============================================================
echo [PHASE 2] Running Project B (Post-Fix/Fixed) Tests
echo ============================================================
echo.

cd Project_B_Fixed

if not exist "requirements.txt" (
    echo ERROR: Project B requirements.txt not found
    exit /b 1
)

REM Setup if needed
if not exist ".setup_done" (
    echo [*] Setting up Project B...
    call setup.bat
    if errorlevel 1 (
        echo ERROR: Project B setup failed
        exit /b 1
    )
    type nul > .setup_done
)

echo [*] Running Project B tests...
python tests\test_post_compat.py
if errorlevel 1 (
    echo WARNING: Project B tests completed with errors
)

cd ..

echo.
echo ============================================================
echo [PHASE 3] Generating Comparison Report
echo ============================================================
echo.

python generate_report.py
if errorlevel 1 (
    echo WARNING: Could not generate full comparison report
)

echo.
echo ============================================================
echo TEST EXECUTION COMPLETE
echo ============================================================
echo.
echo Results files:
echo  - results/results_pre.json  (Project A detailed results)
echo  - results/results_post.json (Project B detailed results)
echo  - compare_report.md         (Summary and comparison)
echo.
echo Log files:
echo  - Project_A_Incompatible/logs/log_pre_*.txt
echo  - Project_B_Fixed/logs/log_post_*.txt
echo.

exit /b 0
