#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Run Project A tests
cd Project_A_Incompatible
bash setup.sh || true
bash run_tests.sh
cp logs/results_pre.json ../results/results_pre.json

# Run Project B tests
cd ../Project_B_Fixed
bash setup.sh || true
bash run_tests.sh
cp logs/results_post.json ../results/results_post.json

cd ..
# Generate compare report
python3 utilities/generate_report.py results/results_pre.json results/results_post.json compare_report.md

echo "All tests finished. Compare report at compare_report.md"
