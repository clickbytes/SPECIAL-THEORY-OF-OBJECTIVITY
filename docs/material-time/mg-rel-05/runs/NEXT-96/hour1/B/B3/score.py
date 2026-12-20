"""Conditional Monte Carlo estimates. The 32 archived starts are held fixed."""
from pathlib import Path
import csv
import json
import numpy as np
from scipy.stats import t
from core import HERE, estimates
from evidence import B, write


def holm(p):
    rank=np.argsort(p)
    adjusted=np.empty_like(p)
    adjusted[rank]=np.minimum(1,np.maximum.accumulate(p[rank]*np.arange(len(p),0,-1)))
    return adjusted


def score(path):
    plan=json.loads((B/'B2/targets.json').read_text())
    k=plan['K']
    scores=np.full((k,32,2,2,4),-1,dtype=np.int64)
    shared={}
    with path.open() as stream:
        for row in csv.DictReader(stream):
            i,h,r,g=(int(row[key]) for key in ('repeat','history','root','g'))
            assert 0<=i<k and 1<=h<=32 and r in (0,1) and g in (6,7)
            dest=scores[i,h-1,r,g-6]
            assert np.all(dest==-1)
            dest[:]=[int(row[j]) for j in ('B_short','S_short','B_long','S_long')]
            for key,field in (((i,h),'slots_sha256'),((i,h,r),'untreated_births_sha256')):
                assert shared.setdefault(key,row[field])==row[field]
    assert np.all(scores>=0)
    x=estimates(scores).mean(axis=1)
    x=np.concatenate((x,x.mean(axis=1,keepdims=True)),axis=1).reshape(k,12)
    means=x.mean(axis=0)
    names=plan['order']
    targets=np.array([plan['targets'][n]['expected'] for n in names])
    margin=np.array([plan['targets'][n]['margin'] for n in names])
    error=means-targets
    se=x.std(axis=0,ddof=1)/np.sqrt(k)
    assert (se>0).all()
    raw=2*t.sf(abs(error/se),k-1)
    adj=holm(raw)
    width=t.ppf(1-.025/12,k-1)*se
    rng=np.random.default_rng(plan['inference_streams']['bootstrap'])
    resamples=np.vstack([x[rng.integers(k,size=(1000,k))].mean(axis=1) for _ in range(20)])
    ci=np.quantile(resamples,[.025/12,1-.025/12],axis=0).T
    met=np.abs(error)+width<margin
    outside=np.abs(error)-width>margin
    cells={}
    for j,name in enumerate(names):
        cells[name]=dict(expected=targets[j],estimate=means[j],error=error[j],se=se[j],
            margin=margin[j],student_error_ci=[error[j]-width[j],error[j]+width[j]],
            student_mean_ci=[means[j]-width[j],means[j]+width[j]],
            bootstrap_mean_ci=ci[j].tolist(),raw_p=raw[j],holm_p=adj[j],
            status='inside' if met[j] else 'outside' if outside[j] else 'unresolved')
    result=dict(K=k,paired_starts=32,conditional_repeats_only=True,
        trigger_audit=bool(np.any(adj<=.05)),minimum_holm=float(min(adj)),
        maximum_fractional_error=float(max(abs(error/targets))),
        maximum_fractional_endpoint=float(max((abs(error)+width)/abs(targets))),
        precision='supported' if met.all() and not plan['underpowered'] else
                  'contradicted' if outside.any() else 'unresolved',
        family='12 simultaneous Bonferroni Student intervals. Holm two-sided tests separately.',
        bootstrap='20000 paired full repeats. Bonferroni percentile intervals as sensitivity.',
        original_history_uncertainty='See B2 targets. No additional archived starts were sampled.',
        cells=cells)
    write(HERE/'statistics.json',result)
    print({k:v for k,v in result.items() if k!='cells'})
    return result


if __name__=='__main__':
    score(HERE/'continuations.csv')
