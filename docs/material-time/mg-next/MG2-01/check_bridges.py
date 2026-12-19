"""Direct edge-removal check of the bridge/trap implementation on gen3."""
import json
from pathlib import Path

import numpy as np
from scipy.sparse.csgraph import connected_components
import run

rows=[]
for model,name in ((1,'D'),(2,'T')):
    edges=[(0,1)]
    n=2
    generator=run.rng(model,31,0)
    while len(edges)<216:
        n=run.step(edges,n,run.GADGETS[name][0],generator)
    perturb=run.Perturbation(edges,n,run.rng(model,31,13))
    perturb.advance(.02)
    perturb.advance(.1)
    A,d=run.adjacency(perturb.edges,n)
    info,masks=run.bridges(A,d)
    union={16:set(),64:set()}
    count=0
    for a,b in perturb.edges:
        B=A.copy()
        B[a,b]=B[b,a]=0
        B.eliminate_zeros()
        components,labels=connected_components(B,directed=False)
        if components==2:
            count+=1
            smaller=np.flatnonzero(labels==np.argmin(np.bincount(labels)))
            for radius in union:
                if len(smaller)<=radius:
                    union[radius].update(smaller.tolist())
    assert count==info['count']
    for radius in union:
        assert set(np.flatnonzero(masks[radius]))==union[radius]
    rows.append(dict(model=name,history=31,generation=3,fraction=.1,bridges=count,
                     F16=info['F16'],F64=info['F64'],passed=True))
Path(__file__).with_name('bridge-check.json').write_text(json.dumps(rows,indent=2)+'\n')
print(rows)
