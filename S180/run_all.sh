#!/usr/bin/env bash
set -e
./setup.sh
./Project_A_Incompatible/run_tests.sh
./Project_B_Fixed/run_tests.sh
python - << 'PY'
import json,os
pre='Project_A_Incompatible/logs/results_pre.json'
post='Project_B_Fixed/logs/results_post.json'
if os.path.exists(pre) and os.path.exists(post):
    with open(pre) as f: a=json.load(f)
    with open(post) as f: b=json.load(f)
    report="""# compare_report\n\nPre results:\n```
"""
    report += json.dumps(a,indent=2)
    report += "\n\nPost results:\n"+json.dumps(b,indent=2)
    with open('shared/compare_report.md','w') as f: f.write(report)
    print('Generated shared/compare_report.md')

import subprocess
subprocess.run(['python','shared/aggregate_results.py'])

else:
    print('Missing results to generate compare report')
PY
