# Compatibility Evaluation: Pre-Fix vs Post-Fix

This repository contains two projects demonstrating a compatibility issue and the applied fixes:

- Project_A_Incompatible: Editor uses modern JavaScript (optional chaining) and CSS Grid advanced features without fallbacks. This leads to failures in older WebKit/Safari-like environments.
- Project_B_Fixed: Editor uses safe access functions, feature detection for CSS Grid, and a CSS flexbox fallback to restore behavior across environments.

Requirements:
- Python 3.8+
- pip
- Docker (optional — see Dockerfile)

Playwright is used for automated testing and requires browsers to be installed via `playwright install`.

How to run (Unix / macOS / WSL):
- Run all tests: ./run_all.sh
- Run Project A tests: cd Project_A_Incompatible && bash setup.sh && bash run_tests.sh
- Run Project B tests: cd Project_B_Fixed && bash setup.sh && bash run_tests.sh

How to run (Windows PowerShell):
- Run all tests: .\run_all.ps1
- Run Project A tests: cd Project_A_Incompatible; .\run_tests.ps1
- Run Project B tests: cd Project_B_Fixed; .\run_tests.ps1

Docker (optional):
- Use `docker build -t compat-test .` to build.
- `docker run --rm -it -p 8000:8000 -p 8001:8001 compat-test`, then run `./run_all.sh` inside the container.

Notes:
- Playwright WebKit approximates Safari behavior. For exact Safari 14 reproduction use a real Safari 14 environment or an appropriate WebKit build.
- The tests start a simple Python static server on ports 8000 and 8001.

Interpreting results:
- Per-project `logs` folder contains JSON logs per test case.
- After running `run_all.sh`, `results/` will contain `results_pre.json` and `results_post.json`.
- `compare_report.md` summarizes pass rates and per-browser logs.

Limitations:
- The WebKit provided by Playwright isn't identical to Safari 14; UA spoofing does not change parsing behavior and should be combined with actual WebKit-based engines for perfect results.
- The included Babel pipeline in `Project_B_Fixed/build` is optional.
