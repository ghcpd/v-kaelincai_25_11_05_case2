#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# run the pre-fix tests
cd Project_A_Incompatible
bash setup.sh || true
bash run_tests.sh
cp logs/results_pre.json ../results/results_pre.json

# run the post-fix tests
cd ../Project_B_Fixed
bash setup.sh || true
bash run_tests.sh
cp logs/results_post.json ../results/results_post.json

# generate report
cd ../utilities
python3 generate_report.py ../results/results_pre.json ../results/results_post.json ../compare_report.md

echo "Completed all tests and generated compare_report.md"
