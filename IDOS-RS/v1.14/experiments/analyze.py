import numpy as np,csv,hashlib
from run import MODES,CASES,response
from stress import names
def analyze():
    assert hashlib.sha256(open('reference_transition.py','rb').read()).hexdigest()=='070c089845659b04d141de41b60645a1e8b39a586255cfb467b97f346a94e758'
    for gain in [1,.35,1.6,3.1]:
        p=v=q=0.
        for _ in range(40):
            h=-gain*(10*p+1.6*v)
            v+=.01*(-1.75+h-1.1*v-3*p)/.22
            p+=.01*v
            q+=h*h/40
        np.testing.assert_allclose(np.array(response(gain))*[-1.75,1.75],[p,np.sqrt(q)],atol=1e-12)
    rng=np.random.default_rng(11112)
    with open('contrasts.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['test','scenario','comparison','history_deg','other_deg','history_minus_other','lo95','hi95'])
        for tag,ls in [('main',CASES),('stress','mixed async reverse lead lag random_angle'.split())]:
            for case in ls:
                if tag=='main':
                    x=np.array([np.concatenate([np.load('_tmp/'+case+str(s)+m+'.npy')[:,0] for s in (201,202,203)]) for m in MODES])
                    methods=MODES
                else:
                    methods=names
                    x=np.concatenate([np.load('_tmp/stress'+case+str(s)+'.npy') for s in (401,402)],axis=1)
                assert np.isfinite(x).all()
                idx=rng.integers(x.shape[1],size=(2000,x.shape[1]),dtype=np.int32)
                for k,m in enumerate(methods[1:],1):
                    d=x[0]-x[k];out.writerow([tag,case,m,*np.round([x[0].mean(),x[k].mean(),d.mean(),*np.percentile(d[idx].mean(1),[2.5,97.5])],6)])
    for case in CASES:
        sample=np.load('sample_'+case+'.npz')['r']
        assert (sample[:,:,0:6,2]==0).all()
        assert (sample[:,:,:,2].sum(2)<=2).all()
        for t in range(6,48):
            assert np.all((sample[0,:,t-4:t,5].mean(1)>.5)==sample[0,:,t,4])
    rows=list(csv.DictReader(open('stress.csv')))
    assert len(rows)==156
    for s in ['401','402']:
        frozen=[float(x['angle']) for x in rows if x['method']=='frozen' and x['seed']==s and x['scenario'] in ('async','reverse')]
        assert len(set(frozen))==2
    assert len(list(csv.DictReader(open('scores.csv'))))==561
    print('Structural and physical checks passed')
if __name__=='__main__':analyze()
