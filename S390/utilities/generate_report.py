#!/usr/bin/env python3
import json
import sys
from pathlib import Path

PRE = Path(sys.argv[1])
POST = Path(sys.argv[2])
OUT = Path(sys.argv[3])

pre = json.loads(PRE.read_text())
post = json.loads(POST.read_text())

# Simple summary metrics
metrics = {}

for label, dataset in [('pre', pre), ('post', post)]:
    total = len(dataset)
    passes = sum(1 for r in dataset if r.get('pass'))
    avg_time = sum(r.get('time', 0) for r in dataset) / max(1, total)
    errors = sum(len(r.get('errors', [])) for r in dataset)
    metrics[label] = {
        'total': total,
        'passes': passes,
        'pass_rate': passes/total if total else 0,
        'avg_time': avg_time,
        'errors': errors
    }

md = []
md.append('# Compatibility Test Compare Report')
md.append('\n')
md.append('## Summary Metrics')
md.append('\n')
md.append('| Phase | Total | Passes | Pass Rate | Avg Time (s) | Errors |')
md.append('|---|---:|---:|---:|---:|---:|')
md.append(f"| Pre-Fix | {metrics['pre']['total']} | {metrics['pre']['passes']} | {metrics['pre']['pass_rate']:.2%} | {metrics['pre']['avg_time']:.2f} | {metrics['pre']['errors']} |")
md.append(f"| Post-Fix | {metrics['post']['total']} | {metrics['post']['passes']} | {metrics['post']['pass_rate']:.2%} | {metrics['post']['avg_time']:.2f} | {metrics['post']['errors']} |")
md.append('\n')
md.append('## Per-Browser Details (pre vs post)')
md.append('\n')

# Map browsers
browser_map = {}
for r in pre:
    browser_map.setdefault(r['browser'], {})['pre'] = r
for r in post:
    browser_map.setdefault(r['browser'], {})['post'] = r

for b, obj in browser_map.items():
    md.append(f'### {b}')
    pre_r = obj.get('pre')
    post_r = obj.get('post')
    md.append('\n')
    if pre_r:
        md.append('Pre-Fix')
        md.append('```json')
        md.append(json.dumps(pre_r, indent=2))
        md.append('```')
    if post_r:
        md.append('Post-Fix')
        md.append('```json')
        md.append(json.dumps(post_r, indent=2))
        md.append('```')
    md.append('\n')

md.append('## Conclusion and Recommendations')
md.append('\n')
md.append('- Project B reduces parser-level syntax errors by avoiding incompatible ES2022 syntax and providing runtime fallbacks.\n')
md.append('- Use build-time transpilation (Babel) or conditional polyfills to reduce overhead.\n')
md.append('- CI should include Playwright tests across browser channels.\n')

OUT.write_text('\n'.join(md))
print('Wrote', OUT)
