"""Variance-only design calculation using centered pilot differences."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent
PILOT=HERE.parent/'next-decision-M-active-pilot'

def main():
    rows=json.loads((PILOT/'histories.json').read_text())
    summary=json.loads((PILOT/'summary.json').read_text())
    complete=[h for h in range(1,33) if all(len(r.get('kernels',{}))==3 for r in rows if r['history']==h)]
    observed=np.array([[np.mean([np.array(row['kernels']['candidate']['metrics'][1]['source'])-np.array(row['kernels']['balanced']['metrics'][1]['source']) for row in rows if row['history']==h],axis=0)] for h in complete]).reshape(-1,2)
    centered=1.25*(observed-observed.mean(axis=0))
    margins=np.array([.05*abs(next(x['means']['passive'] for x in summary['rows'] if x['kernel']=='candidate' and x['g']==5 and x['statistic']==metric)) for metric in ('B_over_M','U')])
    rng=np.random.default_rng([0x4d334151,9])
    grid=[]
    for n in (32,48,64,80,96,112,128):
        successes=0
        for _ in range(20):
            sample=centered[rng.integers(len(centered),size=(1000,n))]
            mu=sample.mean(axis=1)
            width=t.isf(.025/2,n-1)*sample.std(axis=1,ddof=1)/np.sqrt(n)
            successes+=int(np.sum(np.all(np.abs(mu)+width<=margins,axis=1)))
        grid.append(dict(n=n,resolution=successes/20000))
    print(json.dumps(dict(order=['B_over_M','U'],margins=margins.tolist(),centered_inflated_sd=centered.std(axis=0,ddof=1).tolist(),replicates=20000,grid=grid),indent=2))

if __name__=='__main__':
    main()
