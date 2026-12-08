import random,json,itertools
from pathlib import Path
# A builds conductive edges, B sends energy along paths, C removes worn edges for material.
# No shared reward, no direct messages. B discovers routes by graph search over local probes.
def run(seed,build=True,recycle=True,search=True):
 r=random.Random(seed); n=7; edges={(0,1):3,(5,6):3}; stock=8; delivered=0; routes=set(); events=[]; builds=0; recycled=0
 candidates=list(itertools.combinations(range(n),2))
 for t in range(80):
  # A values construction itself; observes free material and missing edges only.
  if build and stock and r.random()<.65:
   missing=[e for e in candidates if e not in edges]
   if missing:
    e=r.choice(missing);edges[e]=3;stock-=1;builds+=1
  # B values delivered energy; observes topology, not A/C goals.
  paths=[]
  if search:
   queue=[(0,)]
   while queue:
    p=queue.pop(0)
    if p[-1]==6: paths.append(p);break
    for v in range(n):
     if v not in p and edges.get(tuple(sorted((p[-1],v))),0)>0:queue.append(p+(v,))
  else:
   p=(0,1,2,3,4,5,6)
   if all(edges.get(tuple(sorted(e)),0)>0 for e in zip(p,p[1:])):paths=[p]
  if paths:
   p=paths[0];delivered+=1;routes.add(p);events.append([t,list(p)])
   for e in zip(p,p[1:]):edges[tuple(sorted(e))]-=1
  # C values recovered material; observes only worn edges.
  if recycle:
   worn=[e for e,w in edges.items() if w==0]
   if worn:
    del edges[r.choice(worn)];stock+=1;recycled+=1
  assert stock+len(edges)==10
 return dict(delivered=delivered,distinct_routes=len(routes),builds=builds,recycled=recycled,events=events)
if __name__=='__main__':
 out={}
 for a,c,b in itertools.product([False,True],repeat=3):
  rows=[run(s,a,c,b) for s in range(100)]
  out[f'build={a},recycle={c},search={b}']={'means':{k:sum(x[k] for x in rows)/100 for k in ['delivered','distinct_routes','builds','recycled']},'multiple_routes':sum(x['distinct_routes']>1 for x in rows),'runs':rows}
 Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2))
 print({k:(v['means'],v['multiple_routes']) for k,v in out.items()})
