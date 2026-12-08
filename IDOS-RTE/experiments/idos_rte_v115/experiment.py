import itertools,json
from pathlib import Path
# A deposits blocks in vacant sites to maximize deposits; B traverses blocks
# to maximize distance. Traversal wears a block out, reopening a deposit site.
# No message, shared reward, or predefined A-B edge. Physics and policies fixed.
def run(stock, wear, order, b_present):
    sites=[0]*4; pos=0; deposits=moves=spent=0; trace=[]
    for t in range(12):
        for actor in order:
            if actor=='A' and stock>0 and 0 in sites:
                i=sites.index(0); sites[i]=1; stock-=1; deposits+=1
            elif actor=='B' and b_present and sites[pos]:
                if wear: sites[pos]=0; spent+=1
                pos=(pos+1)%len(sites); moves+=1
        trace.append(dict(t=t,sites=sites.copy(),stock=stock,spent=spent,pos=pos,deposits=deposits,moves=moves))
    assert stock+sum(sites)+spent==initial_stock(trace,deposits)
    return dict(deposits=deposits,moves=moves,remaining=stock,spent=spent,trace=trace)
def initial_stock(trace,deposits):
    return trace[-1]['stock']+deposits
if __name__=='__main__':
    rows=[]
    for stock,wear,order,present in itertools.product([4,8,12],[False,True],['AB','BA'],[False,True]):
        r=run(stock,wear,order,present)
        assert r['remaining']+sum(r['trace'][-1]['sites'])+r['spent']==stock
        rows.append(dict(stock=stock,wear=wear,order=order,b_present=present,**r))
    Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
    for r in rows:
        if r['stock']==8 and r['order']=='AB': print({k:v for k,v in r.items() if k!='trace'})
    print('conditions',len(rows))
