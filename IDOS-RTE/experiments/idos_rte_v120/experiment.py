import random,itertools,json
from pathlib import Path
# Distinct private observations and local rewards; no messages.
def run(seed,active=(0,1),learn=True,budget=24):
 r=random.Random(seed); x=[r.randrange(4) for _ in range(12)]; total=sum(x); energy=[budget]*2; q=[{},{}]; counts=[0,0]; rewards=[0,0]; trace=[]
 schedule=[(r.randrange(12),r.random(),r.randrange(3)) for _ in range(120)]
 for t,(i,u,explore) in enumerate(schedule):
  a=t%2; j=(i+1)%12; k=(i-1)%12
  # A sees local quantity; B sees two relative gradients.
  obs=x[i] if a==0 else ((x[k]>x[i])-(x[k]<x[i]),(x[j]>x[i])-(x[j]<x[i]))
  if a in active and energy[a]>0:
   vals=q[a].setdefault(obs,[[0,0] for _ in range(3)])
   action=explore if not learn or u<.25 else max(range(3),key=lambda z: vals[z][0]/max(1,vals[z][1]))
   if action:
    # A pushes outward, B pulls inward. Local rewards differ.
    neighbor=k if action==1 else j
    src,dst=(i,neighbor) if a==0 else (neighbor,i)
    before=abs(x[i]-x[neighbor]); reward=-1; energy[a]-=1
    if x[src]>0:
     x[src]-=1;x[dst]+=1;counts[a]+=1
     reward=(1 if x[i]==0 else -0.25) if a==0 else before-abs(x[i]-x[neighbor])
    rewards[a]+=reward
   else: reward=0
   vals[action][0]+=reward;vals[action][1]+=1
  assert sum(x)==total and min(x)>=0 and min(energy)>=0
  trace.append([t,x[:],counts[:],rewards[:],energy[:]])
 return dict(counts=counts,rewards=rewards,energy=energy,trace=trace,learned=[{str(k):v for k,v in d.items()} for d in q])
def main():
 rows=[];summary={}
 for budget,learn in itertools.product([8,24],[False,True]):
  group=[]
  for seed in range(100):
   full=run(seed,learn=learn,budget=budget); solo=[run(seed,(a,),learn,budget) for a in range(2)]
   effect=[full['rewards'][a]-solo[a]['rewards'][a] for a in range(2)]
   group.append(dict(seed=seed,full=full,solo=solo,effect=effect))
  summary[f'{budget}/{learn}']=dict(mean_reward=[sum(g['full']['rewards'][a] for g in group)/100 for a in range(2)],effect_signs=[[sum(g['effect'][a]>0 for g in group),sum(g['effect'][a]<0 for g in group),sum(g['effect'][a]==0 for g in group)] for a in range(2)],mean_moves=[sum(g['full']['counts'][a] for g in group)/100 for a in range(2)])
  rows.append(dict(budget=budget,learn=learn,runs=group))
 Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summary,rows=rows),separators=(',',':')))
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
