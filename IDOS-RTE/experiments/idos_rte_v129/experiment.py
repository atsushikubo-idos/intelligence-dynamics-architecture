import random,json,itertools
from pathlib import Path
# A creates converters, B discovers/composes them, C uses B's output to fund new converters.
def run(seed,feedback,compose,partner):
    n=6; stock=8; devices={}; known=set(); credits=0; successes=0; funded=0; used_funded=0; events=[]
    pairs=list(itertools.permutations(range(n),2))
    for t in range(150):
        r=random.Random(seed*10000+t)
        # baseline construction budget is limited to four initial installations
        if t<4 or (feedback and credits and stock):
            missing=[p for p in pairs if p not in devices]
            if stock and missing:
                p=r.choice(missing); extra=t>=4
                devices[p]=[4,extra];stock-=1
                if extra: credits-=1;funded+=1
        p=r.choice(pairs)
        if p in devices and devices[p][0]>0:known.add(p)
        else:known.discard(p)
        queue=[(0,)];path=None
        while queue:
            q=queue.pop(0)
            if q[-1]==5:path=q;break
            if compose or len(q)==1:
                queue.extend(q+(b,) for a,b in sorted(known) if a==q[-1] and b not in q)
        if path:
            ops=list(zip(path,path[1:]));valid=True;extra=False
            for op in ops:
                if op not in devices or devices[op][0]==0:known.discard(op);valid=False;break
                devices[op][0]-=1;extra|=devices[op][1]
            if valid:
                successes+=1;used_funded+=extra
                if partner:credits+=1
                events.append([t,list(path),extra])
        for p in list(devices):
            if devices[p][0]==0:del devices[p];stock+=1
        assert stock+len(devices)==8
    return dict(success=successes,funded=funded,used_funded=used_funded,events=events)
def main():
    out={}
    for f,c,p in itertools.product([False,True],repeat=3):
        rows=[run(s,f,c,p) for s in range(300)]
        out[f'feedback={f},compose={c},partner={p}']={'means':{k:sum(x[k] for x in rows)/len(rows) for k in ['success','funded','used_funded']},'runs_using_funded':sum(x['used_funded']>0 for x in rows),'runs':rows}
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2));print({k:(v['means'],v['runs_using_funded']) for k,v in out.items()})
if __name__=='__main__':main()
