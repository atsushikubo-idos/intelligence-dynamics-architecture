"""Bounded deterministic model: local goals, environmental coupling, no shared reward."""
import itertools,json
from pathlib import Path

def run(order, mode, coupled=True, a_active=True, b_active=True):
    # A wants heat; B wants stored energy. Each observes only its own local stock.
    # A's activity leaves waste; B can use waste and leaves coolant.
    heat=energy=waste=coolant=0
    trace=[]
    for t in range(12):
        if t==6: mode='changed' if mode=='switch' else mode
        for actor in order:
            if actor=='A' and a_active:
                if heat<6 and (mode!='changed' or coolant>0):
                    heat+=1
                    if coupled: waste+=1
                    if mode=='changed': coolant-=1
            if actor=='B' and b_active:
                if energy<12 and waste>0:
                    waste-=1; energy+=1
                    if coupled: coolant+=1
        # A consumes heat locally, creating ongoing demand.
        heat=max(0,heat-1) if t%2==1 else heat
        trace.append(dict(t=t,heat=heat,energy=energy,waste=waste,coolant=coolant))
    return trace

def main():
    results=[]
    for order in itertools.permutations('AB'):
        for mode in ('stable','switch'):
            for name,flags in [('coupled',(True,True,True)),('isolated',(False,True,True)),('A_absent',(True,False,True)),('B_absent',(True,True,False))]:
                trace=run(order,mode,*flags)
                results.append(dict(order=''.join(order),mode=mode,condition=name,final=trace[-1],trace=trace))
    Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2))
    for r in results: print(r['order'],r['mode'],r['condition'],r['final'])
if __name__=='__main__': main()
