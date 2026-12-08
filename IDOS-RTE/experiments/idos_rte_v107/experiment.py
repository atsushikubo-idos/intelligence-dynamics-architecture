"""Finite illustrative model, not a simulation of human or ASI cognition."""
from itertools import product
import json
from pathlib import Path

# A observes x, B observes y. Each can toggle only its own bit.
# The environment exposes a shared binary outcome, not the other's observation.
# After change, the required relation changes from equality to inequality.
def outcome(x,y,phase):
    return int((x^y)==phase)

def run(x,y,phase,mode):
    # A acts once according to its local observation; B responds.
    x=1-x
    before=outcome(x,y,phase)
    if mode=='shared':
        y=x^phase # full state and current relation available
    elif mode=='translation':
        y=x # old correspondence retained after change
    elif mode=='environment':
        if not before: y=1-y
    elif mode=='blind':
        pass
    return outcome(x,y,phase)

def main():
    results={}
    for phase in (0,1):
        results[str(phase)]={m:sum(run(x,y,phase,m) for x,y in product(range(2),repeat=2)) for m in ('shared','translation','environment','blind')}
    # Counterexample: the same outcome is available, but B loses its ability to act.
    assert results['0']=={'shared':4,'translation':4,'environment':4,'blind':2}
    assert results['1']=={'shared':4,'translation':0,'environment':4,'blind':2}
    # Local observation relabeling: A and B each independently invert their labels.
    # Environment policy does not use those labels, so test all 16 cases per phase.
    relabel={}
    for phase in (0,1):
        successes=0
        for x,y,a,b in product(range(2),repeat=4):
            obs_a=x^a; obs_b=y^b
            # toggle operation is invariant under binary relabeling
            x2=(obs_a^1)^a
            y2=((obs_b^1)^b) if not outcome(x2,y,phase) else y
            successes+=outcome(x2,y2,phase)
        relabel[str(phase)]=successes
    assert relabel=={'0':16,'1':16}
    data={'successes_out_of_4':results,'relabeling_successes_out_of_16':relabel,'limitations':['binary shared feedback fixed','toggle actions fixed','shared success criterion fixed','translation baseline deliberately stale','relabeling is not structural cognitive change','no autonomous protocol generation']}
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
if __name__=='__main__': main()
