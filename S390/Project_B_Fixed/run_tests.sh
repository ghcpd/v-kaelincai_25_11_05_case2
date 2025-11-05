#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python -m pip install -r requirements.txt
python -m playwright install
python tests/test_post_compat.py
echo "Project B tests complete. Results in logs/results_post.json"
