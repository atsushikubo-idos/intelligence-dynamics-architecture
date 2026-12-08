import json,itertools
from pathlib import Path
from base import run
# At each checkpoint, test whether removing i changes the effect of removing j on k.
# All eight coalitions share initial state and exogenous schedule.
rows=[]
for budget,seed in itertools.product([4,24],range(100)):
    runs={tuple(s):run(seed,tuple(s),budget) for n in range(4) for s in itertools.combinations(range(3),n)}
    def count(s,k,t): return runs[tuple(sorted(s))]['trace'][t-1]['counts'][k]
    for k in range(3):
        i,j=[a for a in range(3) if a!=k]
        series=[]
        for t in [15,30,45,60]:
            e0=count([j,k],k,t)-count([k],k,t)
            e1=count([i,j,k],k,t)-count([i,k],k,t)
            series.append(dict(t=t,e_without=e0,e_with=e1,interaction=e1-e0))
        rows.append(dict(budget=budget,seed=seed,target=k,series=series))
summary={}
for b in [4,24]:
    r=[x for x in rows if x['budget']==b]
    summary[b]=dict(total=len(r),nonzero_by_checkpoint=[sum(x['series'][p]['interaction']!=0 for x in r) for p in range(4)],ever_nonzero=sum(any(s['interaction']!=0 for s in x['series']) for x in r),sign_reversal=sum(min(s['interaction'] for s in x['series'])<0<max(s['interaction'] for s in x['series']) for x in r),appears_then_zero=sum(any(s['interaction']!=0 for s in x['series'][:-1]) and x['series'][-1]['interaction']==0 for x in r))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summary,rows=rows),indent=2))
print(json.dumps(summary,indent=2))
print(next(x for x in rows if min(s['interaction'] for s in x['series'])<0<max(s['interaction'] for s in x['series'])))
