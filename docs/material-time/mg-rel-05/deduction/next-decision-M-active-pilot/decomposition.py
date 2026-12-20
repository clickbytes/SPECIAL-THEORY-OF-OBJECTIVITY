"""Retrospective source split and paired kernel contrast. All pilot data are exploratory."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import t

HERE=Path(__file__).resolve().parent

def main():
    source=json.loads((HERE/'histories.json').read_text())
    complete=[h for h in range(1,33) if all(len(r.get('kernels',{}))==3 for r in source if r['history']==h)]
    lookup={(r['history'],r['root']):r for r in source}
    result=[]
    with np.load(HERE/'telemetry.npz',allow_pickle=False) as data:
        for i,M in enumerate((1296,7776)):
            m=np.arange(216,M,5,dtype=float)
            count=len(m)
            products=np.column_stack([1+1/m,1+11/m])
            tails=np.ones_like(products)
            tails[:-1]=np.cumprod(products[:0:-1],axis=0)[::-1]
            weights=tails*np.column_stack([np.ones(count),16*m+32])
            normalize=np.array([[1/M,0],[-(2*M+1)/(2*M*M),1/(2*M*M)]])
            rows=[]
            for h in complete:
                per_root=[]
                for r in (0,1):
                    a=data[f'h{h}_r{r}_candidate'][:count]
                    d=a[:,1,:2]-a[:,0,:2]
                    composition=24*d[:,0]/(32*m)
                    topology=(d[:,1]-12*d[:,0])/(32*m)
                    pieces=[normalize@np.sum(weights*f[:,None],axis=0) for f in (composition,topology)]
                    candidate=np.array(lookup[h,r]['kernels']['candidate']['metrics'][i]['source'])
                    balanced=np.array(lookup[h,r]['kernels']['balanced']['metrics'][i]['source'])
                    np.testing.assert_allclose(sum(pieces),candidate,rtol=2e-12,atol=2e-12)
                    per_root.append([*pieces,candidate-balanced])
                rows.append(np.asarray(per_root).mean(axis=0))
            block=np.asarray(rows)
            for k,name in enumerate(('composition','direct_topology','candidate_minus_balanced')):
                for j,metric in enumerate(('B_over_M','U')):
                    x=block[:,k,j]
                    mu=float(x.mean())
                    sd=float(x.std(ddof=1))
                    width=float(t.ppf(.975,len(x)-1)*sd/np.sqrt(len(x)))
                    result.append(dict(M=M,component=name,metric=metric,mean=mu,history_sd=sd,
                                       pointwise_ci=[mu-width,mu+width]))
    (HERE/'decomposition.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    main()
