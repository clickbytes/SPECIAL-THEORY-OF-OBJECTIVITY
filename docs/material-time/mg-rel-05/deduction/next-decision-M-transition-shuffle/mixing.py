"""Known-start constrained-chain diagnostics and exact active-count conservation."""
import itertools
import json
from pathlib import Path
import numpy as np
from sampler import design,chain,constraint
from development import genealogy_metrics,KERNELS
from exact import PATHS,ages
HERE=Path(__file__).resolve().parent

def counts(labels,d,targets):
    y=np.asarray(labels,dtype=np.int64)
    C=y[0]+np.cumsum(6*y[1:]-y[d[0][1:]])
    assert np.all((C>=0)&(C<=1+5*np.arange(1,len(y))))
    return tuple(int(C[t-1]) for t in targets)

def tiny():
    checked=0
    for slots in PATHS:
        d=design(ages(slots),(4,8))
        for root in (0,1):
            groups={}
            for bits in itertools.product((0,1),repeat=len(slots)):
                y=(root,*bits)
                key=constraint(y,d)
                c=counts(y,d,(4,8))
                if key in groups:
                    assert groups[key]==c
                else:
                    groups[key]=c
                checked+=1
    return checked

def autocorr(x):
    x=np.asarray(x,dtype=float)
    a=x-x.mean()
    norm=np.dot(a,a)
    if norm==0:
        return dict(lag1=None,lag2=None,ess=None)
    ac=[float(np.dot(a[:-k],a[k:])/norm) for k in range(1,len(a))]
    positive=[]
    for val in ac:
        if val<=0:break
        positive.append(val)
    return dict(lag1=ac[0],lag2=ac[1],ess=len(a)/(1+2*sum(positive)))

def main():
    n=(7776-1)//5
    targets=tuple((6**g-1)//5 for g in (3,4,5))
    checks=tiny()
    out=[]
    for h in (1,2):
        with np.load(HERE.parent/'next-decision-M-shuffle'/'pilot'/f'h{h:03d}.npz',allow_pickle=False) as data:
            for r in (0,1):
                d=design(data[f'r{r}_ages'][:n],targets)
                for k,rule in enumerate(KERNELS):
                    source=np.r_[r,data[f'r{r}_{rule}_{rule}_events'][:n]]
                    target=counts(source,d,targets)
                    raw=[chain(source,d,[0x4d3341a2,h,r,k,c],tuple(i*n for i in range(5,201,5))) for c in range(3)]
                    trajectories=[]
                    for stage in range(40):
                        states=[c[stage]['labels'] for c in raw]
                        for x in states:
                            assert counts(x,d,targets)==target
                            checks+=1
                        trajectories.append(dict(proposals=raw[0][stage]['proposals'],accepted=[c[stage]['accepted'] for c in raw],
                            source_hamming=[float(np.mean(x[1:]!=source[1:])) for x in states],
                            pair_hamming=[float(np.mean(a[1:]!=b[1:])) for a,b in itertools.combinations(states,2)],
                            genealogy=[genealogy_metrics(x,d) for x in states]))
                    logs={}
                    for metric in ('source_hamming','second_ancestor','mean_run'):
                        x=np.asarray([z['source_hamming'] if metric=='source_hamming' else [v[metric] for v in z['genealogy']] for z in trajectories])
                        tail=x[19:]
                        logs[metric]=dict(last_half_means=tail.mean(axis=0).tolist(),earlier_tail_means=tail[:10].mean(axis=0).tolist(),
                            later_tail_means=tail[10:].mean(axis=0).tolist(),autocorrelation=[autocorr(tail[:,i]) for i in range(3)])
                    out.append(dict(h=h,root=r,rule=rule,active_counts=target,trajectories=trajectories,diagnostics=logs))
    print(json.dumps(dict(composition_checks=checks,studies=out),indent=2,allow_nan=False))
if __name__=='__main__':main()
