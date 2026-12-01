import random, csv, itertools, statistics
from pathlib import Path
MODES=('fixed','adaptive','recursive','reciprocal')
def run(seed,mode,interval,shock,probe=None):
 r=random.Random(seed); h=a=c=x=.5; frame=1; gain=.2; threshold=.12; authority=.5; active=False; held=.5; residual=[]; trace=[]; births=deaths=meta=0
 for t in range(120):
  e=.25 if t<40 or not shock else (.75 if t<80 else .4)
  sign=-1 if shock and 40<=t<80 else 1
  nh,na,ng=[r.uniform(-.06,.06) for _ in range(3)]
  fresh=t%interval==0
  if fresh: held=e+nh
  report=sign*(e-.5)+na
  # Equal one-event report probes, at shared contact opportunities.
  dh=probe[2] if probe and t==probe[0] and probe[1]=='H' else 0
  da=probe[2] if probe and t==probe[0] and probe[1]=='A' else 0
  decoded=.5+frame*(report+da); human=held+dh
  mismatch=abs(decoded-human)
  if fresh: residual.append((t,report,human)); residual=residual[-12:]
  if mode!='fixed' and fresh and mismatch>threshold:
   # Reinterpret archived paired observations under both frames.
   recent=residual[-(3 if gain>.2 else 1):]
   frame=min((1,-1),key=lambda f:sum(abs(.5+f*b-d) for _,b,d in recent))
   decoded=.5+frame*(report+da)
  if mode in ('recursive','reciprocal') and fresh:
   old=(gain,threshold)
   gain=max(.08,min(.32,gain+(.03 if mismatch>.15 else -.01)))
   threshold=max(.06,min(.25,threshold+(.02 if abs(x-e) < .08 else -.02))) # external evaluation proxy
   meta+=old!=(gain,threshold)
  if mode!='fixed':
   old=active; active=abs(h-a)<(.22 if active else .10)
   births+=active and not old; deaths+=old and not active
   authority=max(.05,min(.95,authority+.04*(1 if abs(decoded-x)<abs(human-x) else -1)+ng))
  if mode=='reciprocal': authority=max(.25,min(.75,authority))
  p=gain*authority; q=gain*(1-authority)
  h,a=(.75-p)*h+p*a+.25*human,(.75-q)*a+q*h+.25*decoded
  if active: c=.6*c+.4*(h+a)/2
  observer='H' if abs(h-x)<abs(a-x) else 'A'
  # Direct action and symbolic report both enter world; collective has memory.
  x=.65*x+.35*((.5*c+.5*(h if observer=='H' else a)) if active else (h+a)/2)
  trace.append((h,a,x,c,frame,gain,threshold,authority,int(active),observer,e))
 return trace,(births,deaths,meta)
def measure(seed,m,i,s):
 b,counts=run(seed,m,i,s); out={}
 for who,j in [('H',1),('A',0)]:
  vals=[]; worlds=[]
  for t in (20,60,100):
   z,_=run(seed,m,i,s,(t,who,.1)); vals.append(statistics.mean(abs(z[k][j]-b[k][j]) for k in range(t,t+10))); worlds.append(statistics.mean(abs(z[k][2]-b[k][2]) for k in range(t,t+10)))
  out[who+'_cross']=min(vals);out[who+'_world']=min(worlds)
 out.update(error=statistics.mean(abs(v[2]-v[-1]) for v in b),births=counts[0],deaths=counts[1],meta=counts[2],frame_changes=sum(a[4]!=z[4] for a,z in zip(b,b[1:])))
 return out
def main():
 rows=[dict(mode=m,interval=i,shock=s,seed=k,**measure(k,m,i,s)) for m,i,s,k in itertools.product(MODES,(1,5,20),(False,True),range(100))]; summary=[]
 for m,i,s in itertools.product(MODES,(1,5,20),(False,True)):
  rr=[r for r in rows if (r['mode'],r['interval'],r['shock'])==(m,i,s)];summary.append(dict(mode=m,interval=i,shock=s,**{k:statistics.mean(r[k] for r in rr) for k in list(rr[0])[4:]}))
 for name,data in [('runs',rows),('summary',summary)]:
  with (Path(__file__).resolve().parents[1]/'results'/f'{name}.csv').open('w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
if __name__=='__main__':main()
