import itertools, json
from model import run
from pathlib import Path
from statistics import mean
# Paired sensitivity to both signs and a shifted intervention time.
rows=[]
for mode,interval in itertools.product(('fixed','adaptive','recursive','guarded'),(5,20)):
 for phase in (0,1):
  vals={who:[] for who in ('H','A')}
  for seed in range(100,130):
   base,_=run(seed,mode,interval,'shift')
   for who in vals:
    scores=[]
    for t in (20+phase,60+phase,100+phase):
     scores.append(max(mean(abs(runval[k][2]-base[k][2]) for k in range(t,t+10)) for runval in [run(seed,mode,interval,'shift',(t,who,amp))[0] for amp in (-.1,.1)]))
    vals[who].append(min(scores))
  rows.append(dict(mode=mode,interval=interval,phase=phase,H=mean(vals['H']),A=mean(vals['A'])))
# General directed graph: reachable enabled vertices equal graph descendants.
checks=0
for n in range(1,4):
 edges=list(itertools.product(range(n),repeat=2))
 for bits in range(1<<len(edges)):
  adj=[{j for k,(i,j) in enumerate(edges) if i==v and bits>>k&1} for v in range(n)]
  for m in range(1<<n):
   reach={i for i in range(n) if m>>i&1}
   while True:
    z=reach|set().union(*(adj[i] for i in reach))
    if z==reach:break
    reach=z
   seen={m}; todo=[m]
   while todo:
    s=todo.pop()
    for i in range(n):
     if s>>i&1:
      for j in adj[i]|{i}:
       z=s^(1<<j)
       if z not in seen:seen.add(z);todo.append(z)
   assert set(i for i in range(n) if any(s>>i&1 for s in seen))==reach
   assert sum(1<<i for i in reach) in seen
   checks+=1
out={'probe_rows':rows,'graph_checks':checks}
Path(__file__).resolve().parents[1].joinpath('results/audit.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
