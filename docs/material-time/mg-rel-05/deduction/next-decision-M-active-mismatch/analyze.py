"""Retrospective mismatch-rate summaries and exact endpoint-bound observables."""
import json
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
M0=216
SIZES=(1296,7776,46656)
NAMES=('candidate','balanced','identity')

def evaluate(raw,starts,kernel):
    d0=sum(sum(a!=b for a,b in zip(u,v)) for u,v in zip(starts['local']['edges'],starts['far']['edges']))
    assert starts['local']['tags']==starts['far']['tags']
    mismatch=raw[:,0,2]!=raw[:,1,2]
    K=np.concatenate(([0],np.cumsum(mismatch,dtype=np.int64)[:-1]))
    delta=raw[:,1,:2].astype(np.int64)-raw[:,0,:2]
    dx=delta[:,0]
    dn=delta[:,1]
    # Pathwise integer consequences of the bound, prior to each event.
    assert np.all(np.abs(dx)<=6*K)
    assert np.all(np.abs(dn-12*dx)<=12*(5*d0+55*K))
    if kernel=='candidate':
        assert np.all(np.abs(12*dx+dn)<=4*(15*d0+201*K))
    if kernel=='identity':
        assert not np.any(K) and not np.any(mismatch)
    return {M:int(np.sum(mismatch[:(M-M0)//5])) for M in SIZES if len(raw)>=(M-M0)//5},len(raw)

def study(folder):
    allrows={}
    events=0
    if folder.name.endswith('-pilot'):
        with np.load(folder/'telemetry.npz',allow_pickle=False) as data:
            for row in json.loads((folder/'histories.json').read_text()):
                h,r=row['history'],row['root']
                for kernel in row.get('kernels',{}):
                    values,n=evaluate(data[f'h{h}_r{r}_{kernel}'],row['starts'],kernel)
                    allrows[h,r,kernel]=values
                    events+=n
    else:
        for path in sorted((folder/'history').glob('*.json')):
            record=json.loads(path.read_text())
            h=record['history']
            with np.load(path.with_suffix('.npz'),allow_pickle=False) as data:
                for row in record['rows']:
                    r=row['root']
                    for kernel in row.get('kernels',{}):
                        values,n=evaluate(data[f'r{r}_{kernel}'],row['starts'],kernel)
                        allrows[h,r,kernel]=values
                        events+=n
    return allrows,events

def summarize(rows,cohort,sizes,subset,kernels):
    histories=sorted(set(h for h,r,k in rows if subset is None or h<=subset))
    complete=[h for h in histories if all((h,r,k) in rows and all(M in rows[h,r,k] for M in sizes) for r in (0,1) for k in kernels)]
    vals=np.array([[[np.mean([rows[h,r,k][M] for r in (0,1)]) for M in sizes] for k in kernels] for h in complete])
    n=len(complete)
    steps=np.asarray([(M-M0)//5 for M in sizes])
    rates=vals/steps
    idx=np.random.default_rng([0x4d334181,cohort,len(sizes)]).integers(n,size=(20000,n))
    boot=vals[idx].mean(axis=1)
    result=dict(histories=n,sizes=sizes,kernels={})
    for j,k in enumerate(kernels):
        counts=vals[:,j].mean(axis=0)
        q=np.quantile(boot[:,j]/steps,[.025,.975],axis=0).T
        item=dict(mean_count=counts.tolist(),mean_rate=(counts/steps).tolist(),rate_pointwise_ci=q.tolist())
        if len(sizes)>1:
            change=np.diff(rates[:,j],axis=1)
            item['paired_rate_change']=change.mean(axis=0).tolist()
            item['paired_rate_change_ci']=np.quantile(change[idx].mean(axis=1),[.025,.975],axis=0).T.tolist()
            if np.all(counts>0) and np.all(boot[:,j]>0):
                denominator=np.diff(np.log(steps))
                beta=np.diff(np.log(counts))/denominator
                bb=np.diff(np.log(boot[:,j]),axis=1)/denominator
                item['finite_count_growth_exponent']=beta.tolist()
                item['finite_count_growth_exponent_ci']=np.quantile(bb,[.025,.975],axis=0).T.tolist()
        result['kernels'][k]=item
    return result

def main():
    all_results={}
    events=0
    for i,tag in enumerate(('pilot','transfer','intervention','boundary')):
        rows,n=study(HERE.parent/f'next-decision-M-active-{tag}')
        events+=n
        kernels=NAMES if tag=='pilot' else NAMES[:2]
        all_results[tag]=dict(events=n,full=summarize(rows,i,SIZES[:2],None,kernels))
        if tag=='transfer':
            all_results[tag]['fixed_first16']=summarize(rows,i,SIZES,16,kernels)
    print(json.dumps(dict(total_events=events,studies=all_results),indent=2,allow_nan=False))

if __name__=='__main__':
    main()
