# Compatibility Evaluation: Pre-Fix vs Post-Fix

This repository contains two projects demonstrating a compatibility issue and the applied fixes:

- Project_A_Incompatible: Editor uses modern JavaScript (optional chaining) and CSS Grid advanced features without fallbacks. This leads to failures in older WebKit/Safari-like environments.
- Project_B_Fixed: Editor uses safe access functions, feature detection for CSS Grid, and a CSS flexbox fallback to restore behavior across environments.

Requirements:
- Python 3.8+
- pip

Playwright is used for automated testing and requires browsers to be installed via `playwright install`.

How to run:
- On Unix-like systems:
  - Run all tests: ./run_all.sh
  - Run Project A tests: cd Project_A_Incompatible && bash run_tests.sh
  - Run Project B tests: cd Project_B_Fixed && bash run_tests.sh
- On Windows (PowerShell):
  - Run all tests: .\run_all.ps1
  - Run Project A tests: cd Project_A_Incompatible; .\run_tests.ps1
  - Run Project B tests: cd Project_B_Fixed; .\run_tests.ps1

Notes:
- The Playwright WebKit engine approximates Safari behavior. For exact Safari 14 reproduction use a real Safari 14 environment or an appropriate WebKit build.
- The tests start a simple Python static server on ports 8000 (Project A) and 8001 (Project B).

Interpreting results:
- The per-project `logs` folder contains JSON logs per test case, e.g., `log_pre_boundary_webkit_webkit.json`.
- The `results_pre.json` and `results_post.json` in the project `logs` folders aggregate per-case results.
- After running `run_all.sh` or `run_all.ps1`, the root `results/` directory contains `results_pre.json` and `results_post.json` for comparison.
- `compare_report.md` summarizes pass rates and timing metrics.

Limitations and caveats:
- A real Safari 14 device may behave differently; UA spoofing does not perfectly emulate engine capabilities.
- The experiments focus on parser-level incompatibility (SyntaxError), layout fallbacks, and polyfill blocking scenarios.
