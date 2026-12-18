"""Offline synthetic benchmark. No hardware interface. Run from this directory."""
from v110 import inputs, response, predict, rms, fit, review, Decision, N, B
import numpy as np, csv
from pathlib import Path
MODES='history fixed_choice angle effort guard geometric strict persistent period frozen rolling'.split()
CASES='stable change gain both noisy mixed burst coincident bias'.split()
TH=1.75
def run(case,seed,budget,threshold=TH):
    # No latent variables or change indices are passed to the decision function.
    r=np.random.default_rng(seed+20000)
    start=r.integers(6,12,N); stop=r.integers(21,29,N); reset=r.integers(38,46,N)
    high=r.choice([1.6,2.1,2.7,3.1],N); low=r.choice([.35,.5,.7,.85],N)
    m=len(MODES); shape=(m,N); hist=[]; records=[]; quality=[]
    spent=np.zeros(shape,int); prev=np.zeros(shape,bool); old=np.full(shape,-1)
    for t,(i,j,w0,x,d,err,z,a) in enumerate(inputs(seed)):
        if not t: w=np.broadcast_to(w0,(m,N,5)).copy()
        mid=(t>=i)&(t<j)&(case not in ('stable','gain'))
        late=(t>=j)&(case not in ('stable','gain'))
        x[mid,:,1]*=-1; x[late,:,1:3]=x[late,:,2:0:-1]
        g=np.ones(N)
        if case in ('both','gain','mixed','burst','coincident','bias'):
            s=j if case=='coincident' else stop
            g=np.where((t>=start)&(t<s),high,np.where((t>=s)&(t<reset),low,1.))
        coeff=np.array([response(float(v)) for v in g])
        noise=.45 if case=='noisy' else .035
        if case in ('mixed','burst'):
            noise=np.where((t>=stop)&(t<reset),.45,.035)[:,None]
        u=-np.clip(np.einsum('nlf,mnf->mnl',x,w),-2,2)
        th=coeff[None,:,0,None]*(d+u); h=coeff[None,:,1,None]*abs(d+u)
        y=th+.006*a; q=h+noise*z
        if case=='burst':q=q+np.where((t==stop)[:,None],1.,0.)
        ob=np.stack([rms(y),rms(q)],axis=-1)
        # Correlation over the 16 trials within each block.
        aa=abs(y)-abs(y).mean(-1,keepdims=True); hh=q-q.mean(-1,keepdims=True)
        rho=(aa*hh).mean(-1)/(rms(aa)*rms(hh)+1e-12)
        if t>=6:
            ratios=ob/np.mean(hist[-4:],axis=0)
            if t==6: initial=np.mean(quality[-4:],axis=0)>.5
            prefer=np.mean(quality[-4:],axis=0)>.5
            alarm,prev=decision(t,ratios,prefer,initial,prev,threshold)
        else:
            alarm=np.zeros(shape,bool); prefer=alarm
        ask=alarm&(spent<budget)
        hist.append(ob); quality.append(rho)
        ref=d+err
        if case=='bias':ref=np.where(mid[:,None],-d+err,ref)
        new=fit(x[:,:12],ref[:,:12])
        newerr=rms(predict(x[:,12:],new)-ref[:,12:])
        olderr=rms(np.einsum('nlf,mnf->mnl',x[:,12:],w)-ref[:,12:])
        check=np.sum(np.sign(ref[:,12:]+u[:,:,12:])==np.sign(y[:,:,12:]),axis=2)>=3
        take=ask&(newerr<olderr)&check
        # Only accepted updates affect the subsequent block. READY is a structural audit.
        for k in np.unique(old[take]):assert review(k,t,t)==Decision.READY
        old=np.where(take,t,old)
        w=np.where(take[:,:,None],new,w)
        k=MODES.index('rolling');w[k]=fit(x,y[k]/response(1.)[0]-u[k]);take[k]=True
        spent+=ask
        records.append(np.stack([rms(th)*180/np.pi,rms(h),ask,take,prefer,rho,ob[:,:,0],ob[:,:,1]],axis=-1))
    return np.stack(records,axis=2),i,j

def decision(t,ratio,prefer,initial,prev,threshold):
    ang,eff=ratio[:,:,0],ratio[:,:,1]
    a=ang>threshold; e=eff>threshold
    flags={'angle':a,'effort':e,'guard':(a|e)&(np.minimum(ang,eff)>.9),
        'history':np.where(prefer,e,a),'fixed_choice':np.where(initial,e,a),
        'geometric':ang*eff>threshold**2,'strict':ang>2.5,'persistent':a&prev,
        'period':np.full_like(a,t in (16,33)),'frozen':a&False,'rolling':a&False}
    return np.stack([flags[name][k] for k,name in enumerate(MODES)]),a

def main():
    with open('scores.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('scenario seed budget threshold policy angle_deg torque_Nm requests accepts remaining_pct updated_pct second_deg switches'.split())
        plans=[(c,2,TH) for c in CASES]+[(c,b,h) for c in ('both','mixed') for b,h in [(1,TH),(3,TH),(2,1.5),(2,2.)]]
        for c,b,h in plans:
            for seed in (201,202,203):
                r,i,j=run(c,seed,b,h)
                if b==2 and h==TH and seed==201:
                    np.savez_compressed('sample_'+c+'.npz',r=r[:,:8].astype('float32'),i=i[:8],j=j[:8])
                before=np.arange(B)<j[:,None]
                for m,name in enumerate(MODES):
                    x=r[m];asks=x[:,:,2];takes=x[:,:,3]
                    assert np.max(asks.sum(1))<=b
                    if name!='rolling':assert np.all(takes<=asks)
                    assert np.isfinite(x).all()
                    metrics=np.column_stack([x[:,:,:2].mean(1),asks.sum(1),takes.sum(1),
                        ((asks*before).sum(1)<b)*100,((takes*~before).sum(1)>0)*100,
                        x[np.arange(N)[:,None],j[:,None]+np.arange(6),0].mean(1),
                        np.count_nonzero(np.diff(x[:,6:,4],axis=1),axis=1) if name=='history' else np.zeros(N)])
                    if name in ('rolling','frozen') or c in ('stable','gain'):metrics[:,4:7]=np.nan
                    out.writerow([c,seed,b,h,name,*np.round(metrics.mean(0),8)])
                    if b==2 and h==TH:
                        np.save('_tmp/'+c+str(seed)+name,metrics)
            print(c,b,h,flush=True)
if __name__=='__main__':
    Path('_tmp').mkdir(exist_ok=True)
    main()
