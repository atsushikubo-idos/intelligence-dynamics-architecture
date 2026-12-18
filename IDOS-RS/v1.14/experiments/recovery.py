"""Counterfactual shadow. Never feeds its observations to the policy."""
from run import *
import stress
def replay(c,seed,engine):
    r,i,j=engine.run(c,seed,2)
    names=engine.MODES
    # Repeat the same engine with an audit-only freeze after the second sensor change.
    # Preserve pre-change actions, sensor draws, physical gains and policy state.
    import inspect
    src=inspect.getsource(engine.run)
    mark='        spent+=ask'
    assert src.count(mark)==1
    src=src.replace('        u=-np.clip','        pre=w.copy()\n        u=-np.clip').replace(mark,
      '        w=np.where((t>=j)[None,:,None],pre,w)\n'+mark)
    scope=vars(engine).copy()
    exec(src,scope)
    shadow,_,_=scope['run'](c,seed,2)
    for k,m in enumerate(names):
        if m in ('frozen','rolling','rolling_gate'):continue
        assert np.array_equal(r[k,:,:,0][np.arange(B)<=j[:,None]],shadow[k,:,:,0][np.arange(B)<=j[:,None]])
        mask=np.arange(B)>=j[:,None]
        d=((shadow[k,:,:,0]-r[k,:,:,0])*mask).sum(1)/mask.sum(1)
        updated=(r[k,:,:,3]*mask).sum(1)>0
        assert np.max(abs(d[~updated]),initial=0)<1e-10
        yield m,d,updated
if __name__=='__main__':
    import run as main
    rng=np.random.default_rng(778)
    with open('recovery.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow('set scenario method N adopted helped harmed unchanged mean_reduction_deg lo hi'.split())
        for tag,engine,seeds,cs in [('main',main,[201,202,203],['change','both','mixed','bias']),('stress',stress,[401,402],['mixed','async','reverse','random_angle'])]:
            for c in cs:
                acc={}
                for seed in seeds:
                    for m,d,u in replay(c,seed,engine):acc.setdefault(m,[]).append((d,u))
                size=len(seeds)*N
                idx=rng.integers(size,size=(2000,size),dtype=np.int32)
                for m,group in acc.items():
                    d,u=[np.concatenate(v) for v in zip(*group)]
                    out.writerow([tag,c,m,size,u.sum(),(d>1e-9).sum(),(d< -1e-9).sum(),(abs(d)<=1e-9).sum(),*np.round([d.mean(),*np.percentile(d[idx].mean(1),[2.5,97.5])],6)])
