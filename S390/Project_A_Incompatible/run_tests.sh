#!/usr/bin/env bash
# Run tests for Project A (Incompatible)
set -e
cd "$(dirname "$0")"
# Start server and run tests
python -m pip install -r requirements.txt
python -m playwright install
python tests/test_pre_compat.py
echo "Project A tests complete. Results in logs/results_pre.json"
