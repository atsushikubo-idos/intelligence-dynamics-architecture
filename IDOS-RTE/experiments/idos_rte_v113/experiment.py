import random,json,itertools
from pathlib import Path

def run(seed, adaptive, feedback, switch):
    rng=random.Random(seed); stock=80; bits=[]; scores={}; counts={}; width=1; a=b=0; last=0; trace=[]
    for t in range(64):
        # B has its own objective: produce alternating pairs; A's previous
        # successful activity optionally changes B's next production pattern.
        bit=(t//2)%2 if not(feedback and last) else 1-(t//2)%2
        if rng.random()<.1: bit=1-bit
        bits.append(bit)
        target=tuple(bits[-(3 if switch and t>=32 else 2):])
        ok=target==((1,0,1) if switch and t>=32 else (0,1))
        # A can test different history windows; no access to B's rule.
        if adaptive and t%8==0 and t:
            width=max((1,2,3),key=lambda w:(scores.get(w,0)/(counts.get(w,0) or 1),-w)) if t%16 else 1+(t//16)%3
        key=(width,tuple(bits[-width:])); n=counts.get(key,0)
        attempt=stock>0 and (n<2 or scores.get(key,0)/n>=.25 or t%7==0)
        last=int(attempt and ok)
        if attempt:
            stock-=1; a+=last; counts[key]=n+1; scores[key]=scores.get(key,0)+last
            counts[width]=counts.get(width,0)+1; scores[width]=scores.get(width,0)+last
        b+=int(t>0 and bits[-1]!=bits[-2])
        trace.append(dict(t=t,bit=bit,width=width,attempt=attempt,success=last,stock=stock))
    assert stock>=0
    return dict(seed=seed,adaptive=adaptive,feedback=feedback,switch=switch,A=a,B=b,attempts=80-stock,widths=sorted({x['width'] for x in trace}),trace=trace)

def main():
    rows=[run(s,a,f,c) for s,a,f,c in itertools.product(range(20),[False,True],[False,True],[False,True])]
    summary=[]
    for a,f,c in itertools.product([False,True],repeat=3):
        r=[x for x in rows if (x['adaptive'],x['feedback'],x['switch'])==(a,f,c)]
        summary.append(dict(adaptive=a,feedback=f,switch=c,**{k:sum(x[k] for x in r)/len(r) for k in ['A','B','attempts']}))
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summary,runs=rows),indent=2))
    print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
