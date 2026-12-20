"""Variance-only sizing on 16 independent-root genealogy repeats."""
import json
import time
import resource
import numpy as np
from scipy.stats import norm,t
from genealogy import *


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(120,120))
    assert 0<resource.getrlimit(resource.RLIMIT_AS)[0]<=3*2**30
    assert digest(B/'g9-plan/prospect.json')=='26be9b69b2997d71b7221893b84d86df5e9f8ced9df73ce6a3743d059b1871a8'
    plan=json.loads((B/'g9-plan/prospect.json').read_text())
    names=list(plan['targets'])
    targets=np.array([v['expected'] for v in plan['targets'].values()])
    states=inputs()
    start=time.monotonic()
    raw=np.array([[[sample(states[h,r],PILOT,h,k,r) for r in range(2)]
                   for h in range(1,33)] for k in range(16)],dtype=object)
    elapsed=time.monotonic()-start
    x=normalized(raw)
    empirical=np.sqrt(x.var(axis=0,ddof=1).sum(axis=0))/32
    exact=exact_sd(states)
    sd=empirical.copy()
    sd[::2]=np.maximum(sd[::2],exact)
    grid=[]
    for k in (64,80,96,112,128,160,192,224,256,320,384,512):
        width=.05*abs(targets)*np.sqrt(k)/(1.25*sd)
        p=float(max(0.,1-np.minimum(1.,2*norm.sf(width-t.isf(.025/6,k-1))).sum()))
        grid.append(dict(K=k,approximate_lower_power=p))
        if p>=.9:
            break
    out=dict(order=names,targets=targets.tolist(),empirical_sd=empirical.tolist(),
             exact_bridge_sd=exact.tolist(),grid=grid,K=k,underpowered=p<.90)
    write(HERE/'sizing.json',out)
    timing=dict(seconds=elapsed,seconds_per_repeat=elapsed/16,
                projected_seconds=elapsed*k/16,linux_kib={line.split(':')[0]:int(line.split()[1])
                 for line in open('/proc/self/status') if line.startswith(('VmPeak','VmHWM'))})
    if not (HERE/'resources.json').exists():
        write(HERE/'resources.json',timing)
    print(out,timing)


if __name__=='__main__':
    main()
