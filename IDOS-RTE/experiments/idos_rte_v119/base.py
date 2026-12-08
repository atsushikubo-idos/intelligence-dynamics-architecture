import random,itertools,json
from pathlib import Path
# Three distinct local policies on a conserved, finite token lattice.
# No agent-to-agent links or messages. Tokens move, not multiply.
def run(seed, active=(0,1,2), budget=24):
    rng=random.Random(seed)
    initial=[rng.randrange(4) for _ in range(12)]
    x=initial[:]; counts=[0]*3; energy=[budget]*3; trace=[]
    schedule=[(rng.randrange(12),rng.randrange(2)) for _ in range(60)]
    for t,(i,coin) in enumerate(schedule):
        a=t%3; j=(i+1)%12; k=(i-1)%12
        # A observes local quantity; B observes a gradient; C observes a triple.
        move=None
        if a==0 and x[i]>=2: move=(i,j)
        if a==1 and x[j]>x[i]: move=(j,i)
        if a==2 and x[i]==0 and x[k]>0 and x[j]>0: move=(k if coin else j,i)
        if a in active and energy[a]>0 and move:
            u,v=move; x[u]-=1; x[v]+=1; energy[a]-=1; counts[a]+=1
        assert sum(x)==sum(initial) and min(x)>=0
        trace.append(dict(t=t,actor=a,state=x[:],counts=counts[:],energy=energy[:]))
    return dict(counts=counts,trace=trace)
def main():
    rows=[]
    for budget,seed in itertools.product([4,24],range(100)):
        full=run(seed,budget=budget)
        removed=[run(seed,tuple(j for j in range(3) if j!=i),budget) for i in range(3)]
        # Paired total intervention effects, including indirect paths, not direct edges.
        effects=[[None if i==j else full['counts'][j]-removed[i]['counts'][j] for j in range(3)] for i in range(3)]
        rows.append(dict(seed=seed,budget=budget,full=full,removed=removed,effects=effects))
    summary={}
    for b in [4,24]:
        r=[v for v in rows if v['budget']==b]; summary[b]={}
        for i,j in itertools.permutations(range(3),2):
            d=[v['effects'][i][j] for v in r]; summary[b][f'{i}->{j}']=[sum(z>0 for z in d),sum(z<0 for z in d),sum(z==0 for z in d),sum(d)/len(d)]
    Path(__file__).with_name('base_results.json').write_text(json.dumps(dict(summary=summary,runs=rows),separators=(',',':')))
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
