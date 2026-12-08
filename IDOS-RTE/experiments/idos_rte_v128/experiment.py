import random,json,itertools
from pathlib import Path
# A installs converters between signal types; B discovers and composes converters by probing.
# C recovers worn converters. No actor-to-actor messages or shared objective.
def run(seed,build,recycle,compose):
 r=random.Random(seed); n=6; stock=8; devices={}; library=set(); used=set(); success=0; probes=0; acquired=0; events=[]
 pairs=list(itertools.permutations(range(n),2))
 for t in range(100):
  if build and stock and r.random()<.7:
   missing=[p for p in pairs if p not in devices]
   if missing: devices[r.choice(missing)]=4;stock-=1
  # B has no topology access: one probe of a randomly selected input/output pair per step.
  p=r.choice(pairs);probes+=1
  if devices.get(p,0)>0: library.add(p)
  else: library.discard(p)
  # Compose previously acquired operations; only execution reveals stale knowledge.
  queue=[(0,)]; path=None
  while queue:
   q=queue.pop(0)
   if q[-1]==5: path=q;break
   if not compose and len(q)>1:continue
   for a,b in sorted(library):
    if a==q[-1] and b not in q:queue.append(q+(b,))
  if path:
   ops=list(zip(path,path[1:]));valid=True
   for op in ops:
    if devices.get(op,0)<=0:library.discard(op);valid=False;break
    devices[op]-=1
   if valid:
    success+=1;used.add(path);events.append([t,list(path)])
  if recycle:
   worn=[p for p,v in devices.items() if v==0]
   if worn:del devices[r.choice(worn)];stock+=1
  assert stock+len(devices)==8
 return dict(success=success,distinct=len(used),composite=sum(len(p)>2 for _,p in events),events=events)
def main():
 out={}
 for b,c,m in itertools.product([False,True],repeat=3):
  rows=[run(s,b,c,m) for s in range(100)]
  out[f'build={b},recycle={c},compose={m}']={'means':{k:sum(x[k] for x in rows)/100 for k in ['success','distinct','composite']},'any_composite':sum(x['composite']>0 for x in rows),'runs':rows}
 Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2));print({k:(v['means'],v['any_composite']) for k,v in out.items()})
if __name__=='__main__':main()
