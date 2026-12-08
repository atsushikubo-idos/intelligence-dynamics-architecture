"""Finite compositional capability experiment; not an autonomous intelligence model."""
import itertools,json
from pathlib import Path
# Each primitive transformation has a distinct owner. Composite capabilities
# are learned only from contiguous, actually executed transformations.
BASE={(0,1),(1,2),(2,3),(3,4)}

def run(trajectory, recursive):
    known=set(BASE); depth={e:0 for e in BASE}; history=[]
    while True:
        available=set(known if recursive else BASE)
        new={(a,d) for a,b in available for c,d in available if b==c and a<d and trajectory.index(a)<trajectory.index(b)<trajectory.index(d)}-known
        if not new: break
        for a,d in new:
            depth[a,d]=1+min(max(depth[a,b],depth[b,d]) for b in range(a+1,d) if (a,b) in available and (b,d) in available)
        known.update(new); history.append(sorted(new))
    return {'capabilities':len(known),'long_capability':(0,4) in known,'rounds':history}

def main():
    global BASE
    trace=list(range(5)); original=set(BASE)
    results={'fixed':{'capabilities':len(BASE),'long_capability':False},'one_level':run(trace,False),'recursive':run(trace,True)}
    checks=0
    for mask in itertools.product([False,True],repeat=4):
        BASE={e for e,m in zip(sorted(original),mask) if m}
        r=run(trace,True)
        expected=sum(all((k,k+1) in BASE for k in range(i,j)) for i in range(5) for j in range(i+1,5))
        assert r['capabilities']==expected
        assert r['long_capability']==all(mask)
        checks+=1
    BASE=original-{(1,2)}
    results['missing_link']=run(trace,True)
    BASE=original
    results['subset_checks']=checks
    Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2))
if __name__=='__main__': main()
