"""Bounded discovery of environment-mediated action sequences; no direct messages."""
import random,json
from pathlib import Path
# A writes two binary switches; B sees only a local lamp and can sample it.
# The lamp responds to a hidden two-action pattern, changed halfway through.
# A observes only its own local payoff (B's sampling changes a local resource).
def run(seed,learn=True,b_present=True,change=True):
    rng=random.Random(seed); target=rng.randrange(4); other=(target+rng.randrange(1,4))%4
    scores=[0.0]*4; counts=[0]*4; repertoire=[]; trace=[]
    for t in range(160):
        if t==80 and change: target=other
        # Generate compositions from two primitive actions, not a supplied partner interface.
        if not learn or rng.random()<.25 or not repertoire:
            seq=(rng.randrange(2),rng.randrange(2)); k=2*seq[0]+seq[1]
        else:
            k=max(repertoire,key=lambda x:scores[x]/counts[x])
            seq=divmod(k,2)
        lamp=int(k==target); sampled=int(b_present and lamp)
        payoff=sampled # fixed local feedback channel, not a shared semantic representation
        if learn:
            if k not in repertoire: repertoire.append(k)
            scores[k]=.85*scores[k]+payoff; counts[k]=.85*counts[k]+1
        trace.append([t,k,lamp,sampled])
    return {'early':sum(x[3] for x in trace[40:80]),'late':sum(x[3] for x in trace[120:]),'trace':trace}
def main():
    out={}
    for learn in (False,True):
      for present in (False,True):
       for change in (False,True):
        key=f'learn={learn},B={present},change={change}'
        runs=[run(s,learn,present,change) for s in range(100)]
        out[key]={'early_mean':sum(r['early'] for r in runs)/100,'late_mean':sum(r['late'] for r in runs)/100,'example':runs[0]}
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2))
    for k,v in out.items(): print(k,v['early_mean'],v['late_mean'])
if __name__=='__main__': main()
