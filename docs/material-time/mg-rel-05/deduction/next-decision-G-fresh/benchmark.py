"""One fixed archived g6 graph to size the later prospective development run."""
import json
from pathlib import Path
import sys
import time

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import cases,digest,switched,Growth,Draws
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import gap_check


def run():
    cohort,h,root,ns,edits,index,_=next(r for r in cases() if r[:3]==("A4r2",121,0))
    rng=[np.random.default_rng([ns,h,s]) for s in range(4)]
    size=(6**6-1)//5
    draws=Draws(np.array([rng[0].integers(1+5*i) for i in range(size)]),
                 *(s.random(size) for s in rng[1:]))
    start=time.perf_counter()
    control=Growth(root);control.grow(draws,3)
    initial=np.asarray(control.edges,dtype="<i4")
    control.grow(draws,6)
    net=Growth(root);net.grow(draws,3)
    net.edges=[tuple(e) for e in switched(initial,edits["far"]).tolist()]
    net.reindex(len(net.incident))
    net.grow(draws,6,control.births)
    raw=np.asarray(net.edges,dtype="<i4")
    assert digest(raw.tobytes())==index[root,6,"far"]["edges_sha256"]
    construction=time.perf_counter()-start
    start=time.perf_counter()
    result=gap_check(int(raw.max())+1,raw)
    compute=time.perf_counter()-start
    expected=index[root,6,"far"]["gap"]
    assert result["status"]=="NUMERICALLY_RESOLVED" and abs(result["gap"]/expected-1)<1e-7
    payload=dict(history=h,root=root,arm="far",edges_sha256=digest(raw.tobytes()),
                 reference_gap=expected,construction_seconds=construction,compute_seconds=compute,**result)
    (HERE/"benchmark.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(payload)


if __name__=="__main__":
    run()
