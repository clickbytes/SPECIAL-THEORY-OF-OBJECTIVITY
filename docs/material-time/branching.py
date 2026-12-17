"""Competing-hazards planning benchmark, synthetic only."""
import json
import platform
import numpy as np
from scipy.special import ndtr
from scipy import __version__ as scipy_version

SEED=20261218
TRIALS=50_000
Z=1.959963984540054
rng=np.random.Generator(np.random.PCG64(SEED))

def probs(a,b,loss,t,ea=.9,eb=.8):
    total=a+b+loss
    f=-np.expm1(-total*t)/total
    pa,pb=a*f*ea,b*f*eb
    return np.array([pa,pb,1-pa-pb])

def settings(case):
    a,b=.005/1.43,.010/1.43
    ea=.9
    if case=='common':
        a*=1.1
        b*=1.1
    elif case=='physical':
        a*=np.exp(.02)
    elif case=='efficiency':
        ea*=np.exp(.02)
    return probs(.005,.010,.002,100), probs(a,b,.008,150,ea)

def logratio(p1,p2):
    return float(np.log(p2[0]/p2[1])-np.log(p1[0]/p1[1]))

def main():
    assert abs(logratio(*settings('null')))<1e-14
    assert abs(logratio(*settings('common')))<1e-14
    assert abs(logratio(*settings('physical'))-logratio(*settings('efficiency')))<1e-14
    rows=[]
    for n in (1000,10000,100000):
        for case in ('null','common','physical','efficiency'):
            p1,p2=settings(case)
            c1=rng.multinomial(n,p1,TRIALS)[:,:2]
            c2=rng.multinomial(n,p2,TRIALS)[:,:2]
            c=np.column_stack((c1,c2))
            valid=np.all(c>0,axis=1)
            c=c[valid]
            vals=np.log(c)@np.array([-1,1,1,-1])
            sd=np.sqrt(np.sum(1/c,axis=1))
            truth=.02 if case=='physical' else 0
            mean=logratio(p1,p2)
            exp_sd=np.sqrt(np.sum(1/(n*np.r_[p1[:2],p2[:2]])))
            reject=float(np.mean(abs(vals)>Z*sd))
            coverage=float(np.mean(abs(vals-truth)<=Z*sd))
            expect=float(ndtr(-Z-mean/exp_sd)+ndtr(mean/exp_sd-Z))
            rows.append(dict(n=n,case=case,valid=int(valid.sum()),zero_count_rate=float(1-valid.mean()),mean=float(vals.mean()),true_logK=truth,
                rejection=reject,coverage=coverage,approx_rejection=expect,
                null_pass=(.044<=reject<=.056) if case in ('null','common') else None,
                coverage_pass=(.944<=coverage<=.956) if case!='efficiency' else None))
    ends=[]
    for gamma,t,loss in ((1,100,.002),(1.43,150,.008)):
        ends.append(.8*probs(.005/gamma,.010/gamma,loss,t)+.2*probs(.020/gamma,.002/gamma,loss,t))
    k=float(np.exp(logratio(*ends)))
    return dict(seed=SEED,trials=TRIALS,python=platform.python_version(),numpy=np.__version__,scipy=scipy_version,rows=rows,mixture_probabilities=[p.tolist() for p in ends],mixture_K=k)

if __name__=='__main__':
    r=main()
    print(json.dumps(r,indent=2))
    assert all(v is not False for row in r['rows'] for v in (row['null_pass'],row['coverage_pass']))
