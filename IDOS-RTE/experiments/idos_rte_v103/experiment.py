"""Bounded constructive interaction model; not an autonomous discovery model."""
import itertools,json
from pathlib import Path
# Each actor has a distinct local transformation; no messages exchanged.
RULES=(('A',frozenset('a'),'b'),('B',frozenset('b'),'c'),('C',frozenset('ac'),'d'),('A',frozenset('d'),'e'),('B',frozenset('ce'),'f'))
def run(order,recursive=True,blocked=()):
    world={'a'}; initial=world.copy(); trace=[]
    while True:
        changed=False
        for i in order:
            actor,req,out=RULES[i]
            if actor not in blocked and req <= (world if recursive else initial) and out not in world:
                world.add(out);trace.append(dict(actor=actor,requires=sorted(req),creates=out));changed=True
        if not changed: break
    return dict(world=sorted(world),trace=trace)
def main():
    orders=list(itertools.permutations(range(len(RULES))))
    results={}
    for label,recursive,blocked in [('recursive',True,()),('initial_only',False,()),('without_B',True,('B',))]:
        runs=[run(o,recursive,blocked) for o in orders]
        results[label]={'orders':len(runs),'final_sizes':sorted(set(len(r['world']) for r in runs)),'reaches_f':sum('f' in r['world'] for r in runs),'example':runs[0]}
    assert results['recursive']['reaches_f']==120
    assert results['initial_only']['final_sizes']==[2]
    assert results['without_B']['final_sizes']==[2]
    Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
if __name__=='__main__':main()
