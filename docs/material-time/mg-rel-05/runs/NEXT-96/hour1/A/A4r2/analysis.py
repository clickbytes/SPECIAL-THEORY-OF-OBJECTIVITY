"""Frozen history-level estimators for the matched passive replication."""
import numpy as np
from scipy.stats import beta, t

NS=1312375093
BANDS=('short','middle','far')
EXPECTED=np.array([1.193993246324474,1.364687281252182])


def analyze(histories):
    assert [r['h'] for r in histories]==list(range(1,129))
    eligible=[r for r in histories if r['eligible']]
    technical=[r['h'] for r in histories if r['errors']]
    k=len(eligible)
    ci=[float(beta.ppf(.025,k,129-k)) if k else 0.,float(beta.ppf(.975,k+1,128-k)) if k<128 else 1.]
    data=[]
    for r in eligible:
        if r['errors']:
            continue
        index={(v['root'],v['g'],v['band']):v for v in r['measurements']}
        values=np.array([[[[index[root,g,band][m] for m in ('gap','U','Z')]
                           for band in BANDS] for g in (5,6)] for root in (0,1)],float)
        values[:,:,:,0]=np.log(values[:,:,:,0])
        data.append(np.diff(values,axis=2).reshape(2,4,3))
    n=len(data)
    result=dict(attempted=128,eligible=k,feasibility_interval95=ci,technical=technical,
                measured=n,decision='INCONCLUSIVE',excluded=[r['h'] for r in histories if not r['eligible']])
    if n<2:
        return result
    paired=np.array(data).mean(axis=1)
    x=paired[:,:,0]
    means=x.mean(axis=0)
    se=x.std(axis=0,ddof=1)/np.sqrt(n)
    if np.any(se==0):
        result['error']='degenerate standard error'
        return result
    p=2*t.sf(abs(means/se),n-1)
    order=np.argsort(p)
    holm=np.empty(4)
    holm[order]=np.minimum(1,np.maximum.accumulate(p[order]*[4,3,2,1]))
    radius=t.ppf(1-.05/8,n-1)*se
    rng=np.random.default_rng([NS,0,8])
    draws=x[rng.integers(n,size=(20000,n))].mean(axis=1)
    pct=np.percentile(draws,[2.5,97.5],axis=0).T
    sd=draws.std(axis=0,ddof=1)
    boot_radius=sd*np.percentile(np.max(abs((draws-means)/sd),axis=1),95)
    table=[]
    for j in range(4):
        g=5+j//2
        a,b=BANDS[j%2:j%2+2]
        positive=int(sum(x[:,j]>0))
        table.append(dict(g=g,ratio=b+'/'+a,estimate=float(np.exp(means[j])),
            roots=np.exp(np.array(data)[:,:,j,0].mean(axis=0)).tolist(),
            raw_p=float(p[j]),holm_p=float(holm[j]),
            simultaneous95=np.exp(means[j]+np.array([-1,1])*radius[j]).tolist(),
            exceeds_practical=bool(means[j]-radius[j]>np.log(1.1)),
            bootstrap95=np.exp(pct[j]).tolist(),
            bootstrap_joint95=np.exp(means[j]+np.array([-1,1])*boot_radius[j]).tolist(),
            delta_U=float(paired[:,j,1].mean()),delta_Z=float(paired[:,j,2].mean()),
            positive=positive,positive_fraction=positive/n,negative=int(sum(x[:,j]<0)),
            worst_best_positive_counts=[positive,positive+128-n]))
    result['table']=table
    target=np.log(EXPECTED)
    alternatives=dict(graded=target,constant=np.zeros(2),early=np.array([sum(target),0]),
                      late=np.array([0,sum(target)]))
    mse={k:float(np.mean((means[2:]-v)**2)) for k,v in alternatives.items()}
    ratios=np.exp(means[2:])/EXPECTED-1
    result['forecast']=dict(mse=mse,relative_errors=ratios.tolist(),
        observed_far_short=float(np.exp(sum(means[2:]))),
        within10_and_best=bool(max(abs(ratios))<=.1 and mse['graded']<min(mse[k] for k in ('constant','early','late'))))
    if n>=120 and not technical:
        if np.all(holm<=.05) and np.all(means>radius):
            result['decision']='SUPPORTED_IN_TESTED_RANGE'
        elif np.any(means+radius<0):
            result['decision']='CONTRADICTED_IN_TESTED_RANGE'
    return result
