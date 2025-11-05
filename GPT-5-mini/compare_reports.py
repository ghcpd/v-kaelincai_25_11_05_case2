import json
from pathlib import Path

root = Path(__file__).resolve().parent
res_pre = root / 'Project_A_Incompatible' / 'results' / 'results_pre.json'
res_post = root / 'Project_B_Fixed' / 'results' / 'results_post.json'
out = root / 'compare_report.md'

def load(p):
    if p.exists():
        return json.loads(p.read_text())
    return []

pre = load(res_pre)
post = load(res_post)

def metrics(results):
    total = len(results)
    passed = sum(1 for r in results if r.get('editor_present'))
    errs = sum(1 for r in results if r.get('error') or any('SyntaxError' in c for c in r.get('console', [])))
    avg_time = sum(r.get('duration',0) for r in results if r.get('duration')) / (passed or 1)
    return {'total': total, 'passed': passed, 'errors': errs, 'avg_time': avg_time}

metrics_pre = metrics(pre)
metrics_post = metrics(post)

with out.open('w', encoding='utf-8') as f:
    f.write('# Compatibility Test Compare Report\n\n')
    f.write('## Summary Metrics\n')
    f.write('Pre-Fix:\n')
    f.write(json.dumps(metrics_pre, indent=2))
    f.write('\n\n')
    f.write('Post-Fix:\n')
    f.write(json.dumps(metrics_post, indent=2))
    f.write('\n\n')
    f.write('## Details (console diffs and snapshots)\n')
    f.write('See Project_A_Incompatible/logs and Project_B_Fixed/logs for per-test JSON outputs.\n')

print('Wrote', out)