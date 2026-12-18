"""Readable single-trajectory reference for the HISTORY arm, offline only.

Inputs are aligned windows from the synthetic study. The reference provider
is called only after a request. No ground truth change index is an input.
This implementation is for inspection. It supplies no robot control interface.
"""
from collections import deque
import numpy as np

def checked(data,shape):
    a=np.asarray(data,dtype=float)
    if a.shape!=shape or not np.isfinite(a).all():
        raise ValueError(f'Expected a finite array of shape {shape}')
    return a

def rms(x):
    return np.sqrt(np.mean(np.square(x)))

def ridge(x,y):
    return np.linalg.solve(x.T@x+4*np.eye(5),x.T@y)

class History:
    def __init__(self, weights, budget=2, threshold=1.75):
        if not isinstance(budget,int) or budget<0 or not np.isfinite(threshold) or threshold<=0:
            raise ValueError("Bad query budget or threshold")
        self.w=checked(weights,(5,)).copy()
        self.left=budget
        self.threshold=threshold
        self.t=0
        self.past=deque(maxlen=4)

    def step(self, features, measured_angle, effort, command, reference):
        """Complete one block, changing the mapping only for the next block.

        features: 16 x 5 observations. measured_angle: 16 signed endpoints
        in radians. effort: 16 noisy trial RMS torques. command: 16 applied
        machine torques. reference: a zero-argument function returning 16
        synchronized reference torques. All torques are in Nm.
        """
        X=checked(features,(16,5))
        y=checked(measured_angle,(16,))
        q=checked(effort,(16,))
        u=checked(command,(16,))
        a=np.abs(y)-np.abs(y).mean()
        b=q-q.mean()
        rho=np.mean(a*b)/(rms(a)*rms(b)+1e-12)
        now=np.array([rms(y),rms(q),rho])
        log=dict(block=self.t,correlation=float(rho),signal='warmup',ratio=None,
                 requested=False,updated=False,reason='warmup')
        if self.t>=6:
            baseline=np.mean(self.past,axis=0)
            k=int(baseline[2]>.5)
            log['signal']=('angle','effort')[k]
            log['prior_correlation']=float(baseline[2])
            if baseline[k]==0:
                # Defensive extension outside the benchmark's nonzero denominators.
                log['reason']='undefined_ratio'
            else:
                log['ratio']=float(now[k]/baseline[k])
                if log['ratio']<=self.threshold:
                    log['reason']='below_or_equal'
                elif self.left==0:
                    log['reason']='budget_exhausted'
                else:
                    z=checked(reference(),(16,))
                    self.left-=1
                    candidate=ridge(X[:12],z[:12])
                    validation=X[12:]
                    old=rms(validation@self.w-z[12:])
                    new=rms(validation@candidate-z[12:])
                    votes=int(np.sum(np.sign(z[12:]+u[12:])==np.sign(y[12:])))
                    log.update(requested=True,old_error=float(old),new_error=float(new),votes=votes)
                    if new>=old:
                        log['reason']='no_error_improvement'
                    elif votes<3:
                        log['reason']='direction_disagreement'
                    else:
                        self.w=candidate
                        log.update(updated=True,reason='accepted')
        self.past.append(now)
        self.t+=1
        log['remaining']=self.left
        return log
