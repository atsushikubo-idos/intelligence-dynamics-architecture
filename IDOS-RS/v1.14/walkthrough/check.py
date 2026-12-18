"""Cross-check the readable history rule against all nine bundled sample sets."""
from pathlib import Path
import sys,json
import numpy as np
from policy import History,rms
base=Path(__file__).resolve().parents[1]/'experiments'
sys.path.insert(0,str(base))
from run import CASES
from v110 import inputs,N,response

def one(case,seed=201):
    r=np.random.default_rng(seed+20000)
    rise=r.integers(6,12,N); fall=r.integers(21,29,N); reset=r.integers(38,46,N)
    hi=r.choice([1.6,2.1,2.7,3.1],N);lo=r.choice([.35,.5,.7,.85],N)
    states=[];log=[]
    ref=np.load(base/f'sample_{case}.npz')['r'][0]
    for t,(i,j,w,x,d,e,z,a) in enumerate(inputs(seed)):
        for k in range(8):
            if t==0:states.append(History(w[k]))
            h=states[k]
            changed=case not in ('stable','gain')
            mid=changed and i[k]<=t<j[k]
            X=x[k].copy()
            if mid:X[:,1]*=-1
            if changed and j[k]<=t:X[:,[1,2]]=X[:,[2,1]]
            stop=j[k] if case=='coincident' else fall[k]
            g=1.
            if case in ('both','gain','mixed','burst','coincident','bias'):
                if rise[k]<=t<stop:g=hi[k]
                elif stop<=t<reset[k]:g=lo[k]
            u=-np.clip(X@h.w,-2,2)
            scale,force=response(g)
            theta=scale*(d[k]+u)
            tau=force*abs(d[k]+u)
            y=theta+.006*a[k]
            sigma=.45 if case=='noisy' or (case in ('mixed','burst') and stop<=t<reset[k]) else .035
            q=tau+sigma*z[k]+int(case=='burst' and t==stop)
            calls=[]
            def read():
                calls.append(t)
                return (-d[k] if case=='bias' and mid else d[k])+e[k]
            entry=h.step(X,y,q,u,read)
            assert len(calls)==int(entry['requested'])
            values=[rms(theta)*180/np.pi,rms(tau),entry['requested'],entry['updated'],
                    entry['signal']=='effort',entry['correlation'],rms(y),rms(q)]
            np.testing.assert_allclose(values,ref[k,t],rtol=1e-6,atol=1e-6)
            if case=='mixed' and k==4: log.append(entry)
    return log
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    for case in CASES:
        log=one(case)
        if log:
            p=Path(__file__).with_name('example.json')
            if p.exists():
                saved=json.loads(p.read_text())
                assert len(saved)==len(log)
                for x,y in zip(saved,log):
                    assert x.keys()==y.keys()
                    for k,v in x.items():
                        if isinstance(v,float):np.testing.assert_allclose(v,y[k],atol=1e-6)
                        else:assert v==y[k]
            else:p.write_text(json.dumps(log,allow_nan=False,indent=2)+'\n')
        print(case,'384 block comparisons OK')
