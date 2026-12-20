"""Fresh synthetic common-slot test of symmetric identity root coupling."""
from itertools import product
from pathlib import Path
import json
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
from mechanisms import TrackedGraph
from phase_analysis import binder

PARAMETERS=((1.,1.),(0.,0.),(.5,.25),(0.,.5),(0.,1.),(.2,.3))
ENTROPY=0x51495243


def run():
    output=[]
    checked=0
    for q,epsilon in PARAMETERS:
        per_level={g:[] for g in range(1,5)}
        for history in range(32):
            parents=np.random.default_rng([ENTROPY,history,64])
            branches=np.random.default_rng([ENTROPY,history,65])
            roots=[TrackedGraph(root) for root in (0,1)]
            births=[0,1]
            for t in range((6**4-1)//5):
                M=len(roots[0].edges)
                index=int(parents.integers(M))
                inheritance,innovation=branches.random(2)
                flip=inheritance>=q and innovation<epsilon
                parent=[g.tags[g.edges[index]] for g in roots]
                chosen=[int(x)^int(flip) for x in parent]
                assert parent[0]+parent[1]==chosen[0]+chosen[1]==1
                for i,g in enumerate(roots):
                    g.replace(index,chosen[i])
                    births[i]+=chosen[i]
                assert len(roots[0].edges)==len(roots[1].edges)==M+5
                assert all(roots[0].tags[e]+roots[1].tags[f]==1
                           for e,f in zip(roots[0].edges,roots[1].edges))
                assert roots[0].d_count+roots[1].d_count==M+5
                assert sum(births)==t+2
                checked+=1
                for g in per_level:
                    if M+5==6**g:
                        per_level[g].append([roots[0].d_count,roots[1].d_count])
        for g,counts in per_level.items():
            raw=np.asarray(counts,dtype=int)
            m=(2*raw-6**g)/(6**g)
            paired=m.mean(axis=1)
            assert np.all(paired==0)
            output.append(dict(q=q,epsilon=epsilon,g=g,counts=counts,
                               root0_mean=float(m[:,0].mean()),root1_mean=float(m[:,1].mean()),
                               paired_mean_variance=float(paired.var(ddof=1)),
                               paired_mean_binder=binder(paired),
                               root_magnetization_gap=float((m[:,1]-m[:,0]).mean())))
    return dict(seed_entropy=ENTROPY,paired_histories_per_cell=32,
                paired_events_checked=checked,rows=output)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
