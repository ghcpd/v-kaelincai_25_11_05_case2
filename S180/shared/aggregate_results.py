import json,os
pre='Project_A_Incompatible/logs/results_pre.json'
post='Project_B_Fixed/logs/results_post.json'
out='shared/aggregated_metrics.json'
if os.path.exists(pre) and os.path.exists(post):
    a=json.load(open(pre))
    b=json.load(open(post))
    def metrics(items):
        total=len(items)
        passes=sum(1 for i in items if i.get('dom_contains_editor'))
        errors=sum(1 for i in items for c in i.get('console',[]) if 'SyntaxError' in c.get('text',''))
        return {'total':total,'pass_rate':passes/total if total else 0,'error_counts':errors}
    outd={'pre':metrics(a),'post':metrics(b),'raw_pre':a,'raw_post':b}
    json.dump(outd,open(out,'w'),indent=2)
    print('Wrote',out)
else:
    print('Missing result files')
