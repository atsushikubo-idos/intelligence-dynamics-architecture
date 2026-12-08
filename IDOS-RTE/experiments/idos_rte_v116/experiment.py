import itertools,json
from pathlib import Path
# A deposits material on a ring; B independently explores traversable sites.
# B's passage compacts deposits, creating persistent traversable surfaces.
# C harvests compacted material, reopening sites for A. No messages.
def run(n, order, compact, harvest, offset):
    cells=[0]*6; stock=n; spent=0; pos=offset; a=b=c=0; trace=[]
    for t in range(36):
        for actor in order:
            if actor=='A' and stock and 0 in cells:
                i=next(i for i in range(6) if cells[(i+t)%6]==0); cells[(i+t)%6]=1;stock-=1;a+=1
            elif actor=='B':
                nxt=(pos+1)%6
                if cells[nxt]:
                    pos=nxt;b+=1
                    if compact: cells[pos]=2
            elif actor=='C' and harvest and 2 in cells:
                i=cells.index(2);cells[i]=0;spent+=1;c+=1
        assert stock+sum(x!=0 for x in cells)+spent==n
        trace.append(dict(t=t+1,cells=cells[:],stock=stock,spent=spent,A=a,B=b,C=c))
    return dict(n=n,order=order,compact=compact,harvest=harvest,offset=offset,A=a,B=b,C=c,stock=stock,trace=trace)
rows=[run(*p) for p in itertools.product([6,12],['ABC','CBA'],[False,True],[False,True],range(6))]
assert all(r['C']==0 for r in rows if not r['compact'] or not r['harvest'])
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
for x,y in itertools.product([False,True],repeat=2):
    rs=[r for r in rows if r['n']==12 and r['compact']==x and r['harvest']==y]
    print(x,y,len(rs),*[round(sum(r[k] for r in rs)/len(rs),3) for k in ['A','B','C','stock']])
print(len(rows))
