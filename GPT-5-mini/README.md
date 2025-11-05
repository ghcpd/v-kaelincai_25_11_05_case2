# Compatibility Experiment: Pre-Fix vs Post-Fix

This workspace contains two projects demonstrating a compatibility bug (modern JS/CSS features breaking older engines) and its remediation.

Structure:
- `Project_A_Incompatible/` - pre-fix implementation using optional chaining and CSS Grid.
- `Project_B_Fixed/` - post-fix implementation with transpiled JS and CSS fallback.
- `test_data.json` - canonical test cases.
- `run_all.ps1` - runs both suites and generates `compare_report.md`.

Quick run (PowerShell on Windows):

```powershell
# from repo root
python -m pip install -r Project_A_Incompatible/requirements.txt
python -m playwright install
# run all tests and compare
./run_all.ps1
```

See `compare_reports.py` to customize the report generation.