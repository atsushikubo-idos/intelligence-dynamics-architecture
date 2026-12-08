import json
from pathlib import Path
# Abstract material rewriting substrate; all primitives and local policies fixed.
def run(a=True,b=True,c=True,renew=True):
    world={'raw':4,'fiber':0,'bridge':0,'signal':0}; trace=[]
    for t in range(8):
        for actor,enabled,src,dst in [('A',a,'raw','fiber'),('B',b,'fiber','bridge'),('C',c,'bridge','signal'),('A',a and renew,'signal','raw')]:
            if enabled and world[src]>0:
                world[src]-=1; world[dst]+=1
                trace.append({'t':t,'actor':actor,'input':src,'output':dst,'world':dict(world)})
            assert sum(world.values())==4
    return {'events':trace,'counts':{x:sum(e['actor']==x for e in trace) for x in 'ABC'},'final':world}
results={k:run(*v) for k,v in {'full':(1,1,1,1),'no_A':(0,1,1,1),'no_B':(1,0,1,1),'no_C':(1,1,0,1),'no_feedback':(1,1,1,0)}.items()}
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
print({k:v['counts'] for k,v in results.items()})
