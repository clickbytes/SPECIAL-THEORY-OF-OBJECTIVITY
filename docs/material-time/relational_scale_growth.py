"""Size-dependent causal order comparison with prior frozen calibration."""
import json, math
import numpy as np
from relational_generative import percolation, permutation, summary

def bounds(n,p):
    m=np.arange(1,n)
    weights=2*(n-m)/(n*(n-1))
    upper=np.minimum(1,np.exp(np.minimum(0,math.log(p)+(m-1)*math.log1p(p))))
    lower=-np.expm1(math.log1p(-p)+(m-1)*math.log1p(-p*p))
    return float(weights@lower),float(weights@upper)

def run():
    rng=np.random.default_rng(20261222); p0=.044; n0=256
    k=p0*n0/math.log(n0)
    records=[]
    for n in [128,512,1024,2048]:
        ref=summary([permutation(rng,n) for _ in range(60)])
        for name,p in [('inverse',p0*n0/n),('logarithmic',p0*n0/n*math.log(n)/math.log(n0)),('square_root',p0*math.sqrt(n0/n))]:
            candidate=summary([percolation(rng,n,p) for _ in range(60)])
            delta=np.array(candidate['mean'])-np.array(ref['mean'])
            pooled=np.hypot(candidate['se'],ref['se'])
            tol=np.maximum([.02,.02,.1],3*pooled)
            lo,hi=bounds(n,p)
            records.append(dict(n=n,rule=name,p=p,candidate=candidate,reference=ref,difference=delta.tolist(),pooled_se=pooled.tolist(),tolerance=tol.tolist(),passes=(np.abs(delta)<=tol).tolist(),pair_bound=[lo,hi]))
    return dict(seed=20261222,prior_p=p0,prior_n=n0,log_coefficient=k,log_asymptotic_pair_upper=(1-1/k)**2 if k>1 else 0,necessary_log_coefficient=1/(1-math.sqrt(.5)),records=records,overall_pass={rule:all(all(a['passes']) for a in records if a['rule']==rule) for rule in ['inverse','logarithmic','square_root']})

if __name__=='__main__':
    print(json.dumps(run(),indent=2,allow_nan=False))
