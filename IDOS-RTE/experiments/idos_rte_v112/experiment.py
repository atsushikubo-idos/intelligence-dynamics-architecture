import itertools,json
from pathlib import Path

def run(pattern, switch, memory, active):
    # B generates a temporal pattern for its own activity; A sees only current bit.
    # A can spend one finite resource per attempt. Success depends on recent history.
    stream=[]; attempts=success=0; budget=24; records=[]; stats={}
    for t in range(48):
        x=pattern[t%len(pattern)] if active else 0
        stream.append(x)
        if t<2: continue
        target=(0,1,0) if not switch or t<24 else (1,0,1)
        key=tuple(stream[-memory:]); n,s=stats.get(key,(0,0))
        attempt=budget>0 and (n==0 or s/n>=0.5 or t%7==0)
        outcome=int(active and tuple(stream[-3:])==target)
        if attempt:
            budget-=1; attempts+=1; success+=outcome
            stats[key]=(n+1,s+outcome)
        records.append(dict(t=t,key=key,attempt=attempt,success=outcome if attempt else None,budget=budget))
    return dict(pattern=pattern,switch=switch,memory=memory,active=active,attempts=attempts,success=success,records=records)

def main():
    patterns=sorted(set(itertools.permutations((0,0,1,1,0,1))))
    rows=[run(p,s,m,a) for p,s,m,a in itertools.product(patterns,(False,True),(1,3),(False,True))]
    summary=[]
    for s,m,a in itertools.product((False,True),(1,3),(False,True)):
        r=[x for x in rows if (x['switch'],x['memory'],x['active'])==(s,m,a)]
        summary.append(dict(switch=s,memory=m,active=a,n=len(r),mean_success=sum(x['success'] for x in r)/len(r),mean_attempts=sum(x['attempts'] for x in r)/len(r)))
    assert all(r['attempts']<=24 and r['success']<=r['attempts'] for r in rows)
    assert all(r['success']==0 for r in rows if not r['active'])
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summary,runs=rows),indent=2))
    print(len(rows),json.dumps(summary))
if __name__=='__main__':main()
