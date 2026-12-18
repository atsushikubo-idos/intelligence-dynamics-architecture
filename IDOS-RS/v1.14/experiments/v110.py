"""Synthetic torque balancing. Offline simulation only. python study.py"""
from pathlib import Path
from functools import lru_cache
import numpy as np, csv, json
from reference_transition import FrameSnapshot, review_transition, Decision
N=512
B=48
MODES=['guard','guard_angle','guard_effort','strict_angle','guard_no_veto','frozen','period','angle','effort','either','either_no_check','rolling','recent_angle','recent_effort','recent_pair','recent_auto','recent_pair_raw']
CASES=['stable','change','gain','both','noisy','drift']
def rms(x): return np.sqrt(np.mean(x*x,axis=-1))
def fit(x,y):
    a=x.swapaxes(-2,-1)
    return np.linalg.solve(a@x+4*np.eye(5),(a@y[...,None]))[...,0]
def predict(x,w): return (x@w[...,None])[...,0]
def inputs(seed):
    r=np.random.default_rng(seed)
    i=r.integers(12,21,N); j=r.integers(29,38,N)
    def draw(size):
        d=r.uniform(-1.5,1.5,(N,size))
        x=r.normal(size=(N,size,5))
        x[:,:,0]=d+.85*x[:,:,0]
        x[:,:,1]=d+.21*x[:,:,1]
        return x,d
    x,d=draw(48)
    w=fit(x,d+r.normal(0,.12,d.shape))
    for b in range(B):
        x,d=draw(16)
        yield i,j,w,x,d,r.normal(0,.12,d.shape),r.normal(size=d.shape),r.normal(size=d.shape)
@lru_cache(None)
def response(gain):
    g=np.float64(gain)
    # Linear dynamics allow batched evaluation by unit impulse response.
    theta=np.zeros_like(g); v=theta.copy(); h2=theta.copy()
    for _ in range(40):
        h=-g*(10*theta+1.6*v)
        v+=.01*(1+ h-1.1*v-3*theta)/.22
        theta+=.01*v
        h2+=h*h/40
    return theta,np.sqrt(h2)
def plant(d,u,g):
    c,h=response(float(g[0]))
    assert np.all(g==g[0])
    return c*(d+u),h*abs(d+u)
def review(old,new,trial):
    def frame(name,src):return FrameSnapshot(name,frozenset(['cue','fallback']),frozenset([src]))
    return review_transition(frame(str(old),'ref'+str(old)),frame(str(new),'ref'+str(new)),
        independent_evidence=frozenset(['check'+str(trial)])).decision
def run(case,mode,seed=112):
    past=[];history=[]; count=np.zeros(N,int); adopted=count.copy(); last=np.full(N,-1)
    for b,(i,j,initial,x,d,err,z,a) in enumerate(inputs(seed)):
        if b==0: w=initial.copy()
        shift=case not in ('stable','gain')
        mid=(i<=b)&(b<j)&shift
        late=(j<=b)&shift
        x[mid,:,1]*=-1
        x[late,:,1:3]=x[late,:,2:0:-1]
        # Gain steps are independent of the sensor change.
        g=np.ones(N)
        if case in ('gain','both'):
            g[:]=2.7 if 8<=b<24 else .4 if 24<=b<42 else 1.
        u=-np.clip(predict(x,w),-2,2)
        theta,h=plant(d,u,g)
        angle=rms(theta+.006*a)
        effort=rms(h+(.45 if case=='noisy' else .035)*z)
        # Infer net torque magnitude from the nominal model, signed angle and known u.
        coef=plant(np.ones((N,1)),np.zeros((N,1)),np.ones(N))[0]
        net=(theta+.006*a)/coef
        inv=rms(net)
        obs=np.column_stack([angle,effort,inv])
        if b==0: warm=obs.copy()
        elif b<6:warm+=obs
        ratio=obs/(warm/6)
        if b<6:ratio[:]=0
        alarm={'period':np.full(N,b in (16,33)),'angle':ratio[:,0]>1.75,
          'effort':ratio[:,1]>1.75,'inverse':ratio[:,2]>1.75}
        for key in ('either','either_no_check'):
            alarm[key]=alarm['angle']|alarm['effort']
        if b>=6:
            rel=obs/np.mean(past[-4:],axis=0)
            alarm['recent_angle']=rel[:,0]>1.75
            alarm['recent_effort']=rel[:,1]>1.75
            for name in ('recent_pair','recent_pair_raw','recent_auto'):
                alarm[name]=(rel[:,0]+rel[:,1])/2>1.75
            # Hold the second query when the partner relaxes while tilt grows or vice versa.
            # Require some corroboration unless the other readout is nearly unchanged.
            alarm["guard_angle"]=rel[:,0]>1.75
            alarm["guard_effort"]=rel[:,1]>1.75
            alarm["strict_angle"]=rel[:,0]>2.5
            joint=(np.max(rel[:,:2],axis=1)>1.75)&(np.min(rel[:,:2],axis=1)>0.9)
            alarm['guard']=joint
            alarm['guard_no_veto']=joint
        past.append(obs)
        ask=alarm.get(mode,np.zeros(N,bool))&(count<2)
        ref=d+err
        if case=='drift':ref=np.where(mid[:,None],-d+err,ref)
        # When requested, obtain synchronized reference labels from a separate log.
        new=fit(x[:,:12],ref[:,:12])
        better=rms(predict(x[:,12:],new)-ref[:,12:])<rms(predict(x[:,12:],w)-ref[:,12:])
        take=ask & (better | (mode in ('either_no_check','recent_pair_raw')))
        if mode in ("guard","guard_angle","guard_effort","strict_angle"):
            # Require agreement in direction with a distinct angle-based estimate
            # of net torque on the held-out examples. No hidden target access.
            consistent=np.sum(np.sign(ref[:,12:]+u[:,12:])==np.sign(net[:,12:]),axis=1)>=3
            take &= consistent
        if mode in ('rolling','recent_auto'):
            new=fit(x,net-u)
            take=np.full(N,True) if mode=="rolling" else alarm.get(mode,np.zeros(N,bool))
            ask=np.zeros(N,bool)
        if mode not in ('rolling','recent_auto'):
            for k in np.flatnonzero(take):
                assert review(last[k],b,b)==Decision.READY
        history.append(np.column_stack([rms(theta)*180/np.pi,rms(h),ask,take,ratio[:,:2],rms(d+u),obs[:,:2]]))
        w=np.where(take[:,None],new,w)
        count+=ask;adopted+=take;last[take]=b
    r=np.stack(history,axis=1)
    return r,i,j
if __name__=='__main__':
    detail={}
    with open('trials.csv','w') as f:
        writer=csv.writer(f); writer.writerow(['case','method','seed_index','deg','Nm','checks','updates','first6_deg','second6_deg','net_Nm'])
        for case in CASES:
            for mode in MODES:
                r,i,j=run(case,mode)
                def after(t):return r[np.arange(N)[:,None],t[:,None]+np.arange(6),0].mean(1)
                vals=np.column_stack([r[:,:,:2].mean(1),r[:,:,2:4].sum(1),after(i),after(j),r[:,:,6].mean(1)])
                for k,row in enumerate(vals):writer.writerow([case,mode,k,*row])
                detail[case+'_'+mode]=r.astype('float32')
                print(case,mode,*np.round(vals.mean(0),4),flush=True)
    np.savez_compressed('blocks.npz',**detail,i=i,j=j)
