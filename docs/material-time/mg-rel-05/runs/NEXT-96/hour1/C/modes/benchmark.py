"""Synthetic and degeneracy checks. No archived graph access."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from solver import aligned_basis,spectrum

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from capacity import passive,rss

n = 64
cycle = np.array([(i,(i+1)%n) for i in range(n)])
x,row = spectrum(cycle,n)
exact = np.sort(1-np.cos(2*np.pi*np.arange(n)/n))[1:10]
delta = np.max(abs(exact-row['values']))
assert delta<1e-10
assert row['overlap']['1'] is None
for rank in ('2','4','8'):
    assert abs(row['overlap'][rank]-1)<1e-8
assert abs(aligned_basis(x,x[:,::-1])-1)<1e-10
edges,_ = passive(6)
t = time.perf_counter()
_,data = spectrum(edges,37326)
print(json.dumps(dict(cycle_delta=float(delta),cycle_overlap=row['overlap'],
                      seconds=time.perf_counter()-t,hwm_kib=rss(),graph='synthetic C2',
                      solver=data),indent=2))
