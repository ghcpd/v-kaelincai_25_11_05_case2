# Compatibility Test Suite

This repository contains two projects:

- Project_A_Incompatible: demonstrates a compatibility bug using optional chaining and CSS Grid
- Project_B_Fixed: provides a compatibility-fixed implementation (transpiled JS, polyfill, CSS fallback)

Setup and run:

1) Install dependencies and Playwright browsers:

   ./setup.sh

2) Run all tests:

   ./run_all.sh

Files produced:
- Project_A_Incompatible/logs/results_pre.json
- Project_B_Fixed/logs/results_post.json
- shared/compare_report.md
- shared/aggregated_metrics.json

Notes on environments: Playwright WebKit is used to emulate Safari; exact Safari 14 engine may not be available; we emulate legacy failure with a query param in Project A server.
