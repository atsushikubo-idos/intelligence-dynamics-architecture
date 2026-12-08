import itertools,json
from pathlib import Path
# A produces a physical configuration x; B attempts an operation u.
# B's own payoff is success; A's own payoff is production count.
# A/B communication policies are idealized, not actual language models.
def run(mode, mapping, changed, budget, feedback):
    remaining=budget; success=attempts=0; produced=0; trace=[]; learned={}
    for t in range(24):
        x=t%4; produced+=1
        target=(x+int(changed and t>=12))%4
        obs=mapping[x]
        if mode=='A': candidates=[target] # oracle shared current actionable state
        elif mode=='B': candidates=[x] # perfect initial translation, stale action mapping
        else:
            key=obs
            candidates=list(range(4))
            if key in learned: candidates.remove(learned[key]); candidates.insert(0,learned[key])
        for u in candidates:
            if remaining==0: break
            remaining-=1; attempts+=1; ok=u==target
            if ok: success+=1
            if mode=='C' and feedback and ok: learned[obs]=u
            trace.append([t,x,obs,u,ok,remaining])
            if ok or not feedback: break
    assert attempts<=budget
    return dict(success=success,attempts=attempts,produced=produced,trace=trace)
def main():
    rows=[]
    for mode,mapping,changed,budget,feedback in itertools.product('ABC',[(0,1,2,3),(0,0,1,1)], [False,True],[24,96],[False,True]):
        rows.append(dict(mode=mode,mapping=mapping,changed=changed,budget=budget,feedback=feedback,**run(mode,mapping,changed,budget,feedback)))
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
    for r in rows:
        if r['changed'] and r['feedback']: print(r['mode'],r['mapping'],r['budget'],r['success'],r['attempts'])
    print('conditions',len(rows))
if __name__=='__main__': main()
