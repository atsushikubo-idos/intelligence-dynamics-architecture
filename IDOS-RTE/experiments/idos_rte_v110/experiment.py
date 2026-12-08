import itertools,json
from pathlib import Path

def run(n, b_present, conversion, order, reserve):
    # Tokens retain mass; A sees usable stock, B sees untreated stock.
    raw=n; usable=0; spent=0; a=b=0; trace=[]
    for t in range(12):
        for actor in order:
            if actor=='B' and b_present and raw>reserve:
                raw-=1; b+=1
                if conversion: usable+=1
                else: spent+=1
            if actor=='A' and usable:
                usable-=1; spent+=1; a+=1
        assert raw+usable+spent==n
        trace.append(dict(t=t+1,raw=raw,usable=usable,spent=spent,A=a,B=b))
    return dict(n=n,B_present=b_present,conversion=conversion,order=order,reserve=reserve,A=a,B=b,trace=trace)

def main():
    rows=[run(*p) for p in itertools.product([4,8],[False,True],[False,True],['AB','BA'],[0,2])]
    for r in rows:
        assert r['A']==(r['n']-r['reserve'] if r['B_present'] and r['conversion'] else 0)
        assert r['B']==(r['n']-r['reserve'] if r['B_present'] else 0)
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
    print('verified',len(rows),'conditions')
    for r in rows:
        if r['n']==4 and r['order']=='BA' and r['reserve']==0: print({k:v for k,v in r.items() if k!='trace'})
if __name__=='__main__': main()
