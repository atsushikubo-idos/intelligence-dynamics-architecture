"""Integrated pilot with endogenous generator pruning; fixed interpreter."""
import random, statistics as st, itertools, csv
from pathlib import Path
MODES=('fixed','adaptive','recursive','guarded')
def run(seed,mode,interval,scenario,probe=None):
 r=random.Random(seed); h=a=c=x=held=.5; active=False; frame=1; mask=15; gain=.2; authority=.5; threshold=.12; history=[]; trace=[]; changes=births=deaths=0
 for t in range(120):
  e=.25 if t<60 or scenario=='stable' else .75
  sign=-1 if t>=60 and scenario!='stable' else 1
  nh,na,ng=[r.uniform(-.06,.06) for _ in range(3)]
  fresh=t%interval==0
  if fresh: held=e+nh
  human=held; report=sign*(e-.5)+na
  if probe and t==probe[0]:
   if probe[1]=='H': human+=probe[2]
   else: report+=probe[2]
  decoded=.5+frame*report; mismatch=abs(decoded-human)
  if fresh:
   history=(history+[(report,human)])[-8:]
   if mode!='fixed':
    # Four operations: frame, gain, authority, trigger. Same candidate budget.
    if mask&1 and mismatch>threshold:
     frame=min((1,-1),key=lambda f:sum(abs(.5+f*b-d) for b,d in history[-3:]))
    if mask&2: gain=max(.08,min(.32,gain+(.03 if mismatch>.15 else -.01)))
    if mask&4: authority=max(.05,min(.95,authority+.04*(1 if abs(decoded-x)<abs(human-x) else -1)+ng))
    if mask&8: threshold=max(.06,min(.25,threshold+(.02 if mismatch<.08 else -.02)))
    if mode in ('recursive','guarded'):
     old=mask
     # Each enabled operation can toggle its own or neighboring permission.
     # Low residual favors cheaper generators; high residual favors expansion.
     options={mask}|{mask^(1<<j) for i in range(4) if mask>>i&1 for j in (i,(i+1)%4)}
     if mode=='guarded': options={m for m in options if m!=0}
     mask=min(options,key=lambda m:((.08-mismatch)*m.bit_count(),m!=old,m))
     changes+=mask!=old
  decoded=.5+frame*report
  old=active; active=abs(h-a)<(.22 if active else .10) if mode!='fixed' else False
  births+=active and not old; deaths+=old and not active
  p=gain*authority;q=gain*(1-authority)
  h,a=(.75-p)*h+p*a+.25*human,(.75-q)*a+q*h+.25*decoded
  if active:c=.6*c+.4*(h+a)/2
  observer=h if abs(h-x)<abs(a-x) else a
  x=.65*x+.35*(.5*c+.5*observer if active else (h+a)/2)
  trace.append((h,a,x,mask,e,frame))
 return trace,(changes,births,deaths)
def measure(seed,m,i,s):
 b,c=run(seed,m,i,s); out=dict(early_error=st.mean(abs(v[2]-v[4]) for v in b[:60]),late_error=st.mean(abs(v[2]-v[4]) for v in b[60:]),closed=int(b[-1][3]==0),final_enabled=b[-1][3].bit_count(),changes=c[0],births=c[1],deaths=c[2])
 for who,j in [('H',1),('A',0)]:
  vals=[]; worlds=[]
  for t in (20,60,100):
   z,_=run(seed,m,i,s,(t,who,.1));vals.append(st.mean(abs(z[k][j]-b[k][j]) for k in range(t,t+10)));worlds.append(st.mean(abs(z[k][2]-b[k][2]) for k in range(t,t+10)))
  out[who+'_cross']=min(vals);out[who+'_world']=min(worlds)
 return out
def main():
 rows=[dict(mode=m,interval=i,scenario=s,seed=k,**measure(k,m,i,s)) for m,i,s,k in itertools.product(MODES,(1,5,20),('stable','shift'),range(100))];summary=[]
 for m,i,s in itertools.product(MODES,(1,5,20),('stable','shift')):
  rr=[r for r in rows if (r['mode'],r['interval'],r['scenario'])==(m,i,s)];summary.append(dict(mode=m,interval=i,scenario=s,**{k:st.mean(v[k] for v in rr) for k in list(rr[0])[4:]}))
 for name,data in [('runs',rows),('summary',summary)]:
  with (Path(__file__).resolve().parents[1]/'results'/f'{name}.csv').open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
if __name__=='__main__':main()
