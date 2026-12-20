"""Plan the four adjacent-band tests without using any replication, g6 or blind data."""
from pathlib import Path
import numpy as np
from scipy.stats import t, beta, nct
import json
import hashlib

HERE=Path(__file__).resolve().parent
PILOT=HERE.parent/'A4/training.jsonl'
MC=20000
ALPHA=.05
RATIO=1.10
SEED=2026122044


def power():
    rows={r['key']:r['gap'] for r in map(json.loads,PILOT.read_text().splitlines())}
    x=np.array([[[rows[f'h{h}_r{r}_g5_{a}_passive'] for a in ('short','middle','far')]
                 for r in (0,1)] for h in range(1,9)])
    v=np.diff(np.log(x),axis=2).mean(axis=1)
    n0=len(v)
    sd=v.std(axis=0,ddof=1)
    delta=np.log(RATIO)
    # Preserve the paired joint residual law and correct the empirical variance divisor.
    y=(v-v.mean(axis=0))*np.sqrt(n0/(n0-1))+delta
    result=[]
    rng=np.random.default_rng(SEED)
    for n in range(32,201,8):
        freq=rng.multinomial(n,[1/n0]*n0,size=MC)
        critical=t.ppf(1-ALPHA/8,n-1)
        means=freq@y/n
        variance=np.maximum(0,(freq@(y*y)-n*means**2)/(n-1))
        successes=(means>critical*np.sqrt(variance/n)).sum(axis=0)
        lower=beta.ppf(.025,successes,MC+1-successes)
        # Both g5 and g6 are required. No cross-size dependence assumption in this union bound.
        bound=max(0,1-2*sum(1-lower))
        gaussian=nct.sf(critical,n-1,delta*np.sqrt(n)/sd)
        normal_bound=max(0,1-2*sum(1-gaussian))
        result.append(dict(n=n,power=(successes/MC).tolist(),lower=lower.tolist(),
                           joint_bound=bound,normal_bound=normal_bound))
    first=next((x['n'] for x in result if min(x['joint_bound'],x['normal_bound'])>=.90),None)
    return dict(pilot_sha256=hashlib.sha256(PILOT.read_bytes()).hexdigest(),MC=MC,seed=SEED,
                ratio=RATIO,sd=sd.tolist(),first=first,grid=result)


if __name__=='__main__':
    out=power()
    print(out['first'],out['sd'])
    for row in out['grid']:
        print(row['n'],row['joint_bound'],row['normal_bound'])
    path=HERE/'power.json'
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if path.exists():
        assert path.read_text()==text
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)
