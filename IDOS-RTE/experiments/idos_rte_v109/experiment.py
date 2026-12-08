import itertools,json
from pathlib import Path

def run(recycle=True, fast=1, order='AB', stock=12, present=True):
    raw, waste, recovered, lost = stock,0,0,0
    a=b=0; history=[]
    for t in range(12):
        aa=bb=0
        for actor in order:
            if actor=='A':
                if raw: raw-=1; waste+=1; a+=1; aa+=1
                elif recovered: recovered-=1; waste+=1; a+=1; aa+=1
            elif present:
                for _ in range(fast):
                    if waste:
                        waste-=1; b+=1; bb+=1
                        if recycle and b%2==0: recovered+=1
                        else: lost+=1
        assert raw+waste+recovered+lost==stock
        history.append(dict(t=t+1,raw=raw,waste=waste,recovered=recovered,lost=lost,A=aa,B=bb))
    return dict(recycle=recycle,fast=fast,order=order,stock=stock,present=present,A=a,B=b,history=history)

if __name__=='__main__':
    rows=[run(*p) for p in itertools.product([False,True],[1,3],['AB','BA'],[4,8],[False,True])]
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
    for r in rows:
        if r['stock']==4 and r['order']=='AB': print({k:v for k,v in r.items() if k!='history'},r['history'][-1])
    print('conditions',len(rows))
