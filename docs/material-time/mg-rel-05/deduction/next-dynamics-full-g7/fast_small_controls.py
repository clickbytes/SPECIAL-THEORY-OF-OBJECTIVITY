"""Independent exact-dense/rational-inertia small fixtures for the R4 candidate."""
import argparse
from pathlib import Path
import resource
import time

import numpy as np
from scipy.linalg import eigh

import fast_executor as r4
from gap_index import incidence,rational_inertia,path,cycle,exact_controls
from native import digest


def run(output):
    start=time.perf_counter();r4.engine.atomic.enforce_worker_limits()
    fixtures=[('K2',2,[(0,1)]),('path17',17,path(17)),('cycle24',24,cycle(24)),
        ('star32',32,[(0,i) for i in range(1,32)]),('barbell24',24,[(i,j) for s in (0,12) for i in range(s,s+12) for j in range(i+1,s+12)]+[(11,12)]),
        ('D',6,[(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)])]
    rows=[]
    for name,n,edges in fixtures:
        lap,degree,_,_=incidence(n,edges);dense=float(eigh(lap.toarray(),np.diag(degree),eigvals_only=True)[1])
        candidate=r4.call_candidate(r4.fast_candidate,n,edges);reference=r4.call_candidate(r4.N02,n,edges)
        selection=r4.fast_first(n,edges,fallback_solver=lambda n,e:reference)
        valid=r4.fast_gate(candidate);interval=None;relative=None
        if valid:
            b=candidate['brackets'][-1];lower=rational_inertia(lap,degree,b['lower']);upper=rational_inertia(lap,degree,b['upper'])
            interval=dict(lower=lower,upper=upper,exact_ok=lower==(1,0) and upper[0]>=2 and upper[1]==0)
            relative=abs(candidate['gap']/dense-1)
        rows.append(dict(name=name,n=n,dense_gap=dense,candidate=r4.clean(candidate),reference=r4.clean(reference),
            production_selection=selection['fast_first']['selected'],production_status=selection['status'],
            valid_candidate=valid,relative_dense_error=relative,exact_interval=interval,
            status='PASS' if valid and relative<=1e-7 and interval['exact_ok'] else 'HELD_CANDIDATE'))
    checks=exact_controls()
    result=dict(rows=rows,exact_inertia_controls=checks,no_wrong_inertia=not any(r['wrong'] for r in checks),
                code_sha256=digest(r4.code_manifest()),seconds=time.perf_counter()-start,peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    r4.engine.atomic.atomic_json(Path(output),result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args();r=run(a.output)
    for row in r['rows']:print(row['name'],row['status'],row['production_selection'],row['relative_dense_error'])
    print('wrong inertia?',not r['no_wrong_inertia'])
