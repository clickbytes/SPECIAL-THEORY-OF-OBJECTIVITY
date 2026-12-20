"""Frozen six-cell g8 diagnostics, conditional on the original g3 starts."""
import csv
import json
from pathlib import Path
import math
import sys
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path.insert(0,str(B))
from evidence import write

M=6**8
K=80
NS=0x4e384249
NAMES=[r+'_'+v for r in ('T','D','pooled') for v in ('B_over_M','U')]


def assess(table):
    targets=json.loads((B/'g8-plan/prospect.json').read_text())['targets']
    predictions=np.array([targets[k]['expected'] for k in NAMES])
    raw=np.full((K,32,2,2),np.nan)
    slots={}
    with table.open() as stream:
        for row in csv.DictReader(stream):
            k,h,r=[int(row[j]) for j in ('repeat','history','root')]
            assert 0<=k<K and 1<=h<=32 and r in (0,1)
            assert slots.setdefault((k,h),row['slots_sha256'])==row['slots_sha256']
            assert len(row['births_sha256'])==len(row['slots_sha256'])==64
            d=raw[k,h-1,r]
            assert np.isnan(d).all()
            d[0]=(int(row['B_long'])-int(row['B_short']))/M
            d[1]=(int(row['S_long'])-int(row['S_short']))/(2*M*M)
    assert np.isfinite(raw).all()
    def flatten(x):
        return np.concatenate([x,x.mean(axis=1,keepdims=True)],axis=1).reshape(len(x),6)
    x=flatten(raw.mean(axis=1))
    mean=x.mean(axis=0)
    se=x.std(axis=0,ddof=1)/math.sqrt(K)
    assert np.all(se>0.)
    half=t.isf(.025/6,K-1)*se
    error=mean-predictions
    p=2*t.sf(abs(error)/se,K-1)
    adjusted=np.empty_like(p)
    rank=np.argsort(p)
    adjusted[rank]=np.minimum(1,np.maximum.accumulate(p[rank]*np.arange(6,0,-1)))
    def quantiles(data,stream):
        rng=np.random.default_rng([NS,0,stream])
        draws=np.vstack([data[rng.integers(len(data),size=(1000,len(data)))].mean(axis=1)
                         for _ in range(20)])
        return np.quantile(draws,[.025/6,1-.025/6],axis=0).T
    bootstrap=quantiles(x,0)
    initial=json.loads((B/'B1/law-check.json').read_text())['pairs']
    before=np.array([[r['delta']['B'],r['delta']['Z']] for r in initial],float)
    b,z=[arr*math.prod(1+a/m for m in range(216,M,5)) for arr,a in zip(before.T,(1,11))]
    original=flatten(np.stack((b/M,(z-(2*M+1)*b)/(2*M*M)),axis=1).reshape(32,2,2))
    np.testing.assert_allclose(original.mean(axis=0),predictions,rtol=1e-10,atol=0.)
    history=quantiles(original,1)
    margin=.05*abs(predictions)
    inside=abs(error)+half<margin
    outside=abs(error)-half>margin
    result=dict(g=8,archived_histories=32,repeats=K,root_starts=64,
                trigger_audit=bool(np.any(adjusted<=.05)),
                precision='supported' if inside.all() else 'contradicted' if outside.any() else 'unresolved',
                maximum_fractional_error=float(max(abs(error/predictions))),
                maximum_fractional_endpoint=float(max((abs(error)+half)/abs(predictions))),
                minimum_holm=float(min(adjusted)),cells={})
    for i,name in enumerate(NAMES):
        result['cells'][name]=dict(prediction=predictions[i],margin=margin[i],estimate=mean[i],
            error=error[i],se=se[i],raw_p=p[i],holm_p=adjusted[i],
            student_mean_ci=[mean[i]-half[i],mean[i]+half[i]],
            bootstrap_mean_ci=bootstrap[i].tolist(),original_history_ci=history[i].tolist(),
            position='inside' if inside[i] else 'outside' if outside[i] else 'unresolved')
    write(HERE/'statistics.json',result)
    return result


if __name__=='__main__':
    print(assess(HERE/'continuations.csv'))
