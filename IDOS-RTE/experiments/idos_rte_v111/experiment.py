import itertools,json
from pathlib import Path

def run(mapping, order, learning, present, switch):
    # B produces a physical configuration; A sees only a local sensor label.
    # B's local reward is production, A's is successful use. No messages.
    memory={}; trace=[]; stock=24; produced=used=0
    for t in range(24):
        phase=int(switch and t>=12)
        if present and stock:
            physical=order[t%3]; stock-=1; produced+=1
            label=mapping[physical]
            effective=(physical==phase)
            # A explores both actions, then uses its own observed outcomes.
            action=memory.get(label,t//3%2) if learning else 1
            success=int(action==1 and effective)
            used+=success
            if learning:
                # Failed attempts to use cause exploration of the alternative;
                # abstention is followed by a new probe on next encounter.
                memory[label]=1 if action==0 or success else 0
            trace.append(dict(t=t,physical=physical,label=label,action=action,success=success,phase=phase))
    return dict(produced=produced,used=used,first=sum(x['success'] for x in trace if x['t']<12),second=sum(x['success'] for x in trace if x['t']>=12),trace=trace)

def main():
    rows=[]
    for m,o,l,p,s in itertools.product(itertools.permutations(range(3)),itertools.permutations(range(3)),[False,True],[False,True],[False,True]):
        r=run(m,o,l,p,s); rows.append(dict(mapping=m,order=o,learning=l,present=p,switch=s,**r))
        assert r['used']<=r['produced']<=24
    summary=[]
    for l,p,s in itertools.product([False,True],repeat=3):
        subset=[r for r in rows if (r['learning'],r['present'],r['switch'])==(l,p,s)]
        summary.append(dict(learning=l,present=p,switch=s,n=len(subset),first=sum(r['first'] for r in subset)/len(subset),second=sum(r['second'] for r in subset)/len(subset)))
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summary,runs=rows),indent=2))
    print(json.dumps(summary))
if __name__=='__main__':main()
