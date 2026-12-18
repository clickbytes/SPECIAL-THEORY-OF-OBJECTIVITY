"""Finite-volume link-valency diagnostic under the frozen protocol."""
import json, math, itertools
import numpy as np
from scipy.special import exp1

def records(a):
    if len(a)==0:return 0
    return 1+int(np.count_nonzero(a[1:]<np.minimum.accumulate(a)[:-1]))

def run():
    exact=[]
    for n in range(1,7):
        m=sum(records(np.array(p)) for p in itertools.permutations(range(n)))/math.factorial(n)
        h=sum(1/i for i in range(1,n+1))
        assert math.isclose(m,h,rel_tol=1e-14)
        exact.append(dict(n=n,enumerated=m,harmonic=h))
    rng=np.random.default_rng(20261223); reps=300; data=[]
    for lam in [10,100,1000,10000,100000]:
        obs=np.array([records(rng.random(rng.poisson(lam))) for _ in range(reps)])
        target=math.log(lam)+float(np.euler_gamma)+float(exp1(lam))
        data.append(dict(lam=lam,mean=float(obs.mean()),se=float(obs.std(ddof=1)/math.sqrt(reps)),expected=target))
    return dict(seed=20261223,reps=reps,conditional_exact=exact,data=data)

if __name__=='__main__':
    print(json.dumps(run(),indent=2,allow_nan=False))
