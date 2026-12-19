"""Independently verify matched composition, stored energies and small trap fractions."""
from collections import deque
from pathlib import Path
import hashlib
import json

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / 'data/b0.5-l1'


def reach(adj, start, blocked):
    seen = {start}
    work = deque([start])
    while work:
        a = work.popleft()
        for b in adj[a]:
            if (min(a,b), max(a,b)) == blocked or b in seen:
                continue
            seen.add(b)
            work.append(b)
    return seen


def brute_f64(edges, n):
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert len(reach(adj,0,None)) == n
    trap = set()
    for a,b in edges:
        smaller = reach(adj,a,(min(a,b),max(a,b)))
        if len(smaller) == n:
            continue
        if len(smaller)>n-len(smaller):
            smaller=set(range(n))-smaller
        if len(smaller)<=64:
            trap.update(smaller)
    return len(trap)/n


if __name__ == '__main__':
    records=[]
    for rep in range(51,59):
        for n in (174,1038,6222,37326):
            pair=[]
            for variant in ('C1','C2'):
                p=DATA/str(rep)/variant/f'{n}.npz'
                row=json.loads(p.with_suffix('.json').read_text())
                assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
                with np.load(p) as data:
                    e,s,events=data['edges'], data['states'],data['events']
                    assert len(e)==1+5*(n-2)//4 and len(s)==n
                    # Label order (-,-),(-,+),(+,-),(+,+): high bit is sector s.
                    differences=np.bitwise_xor(s[e[:,0]],s[e[:,1]])
                    energy=int(np.array([0,8,2,11])[differences].sum())
                    assert energy==row['energy']==events[-1,-1]
                    count=int(np.count_nonzero(events[:,2]==0))
                    assert np.isclose(count/len(events),row['D_fraction'])
                    measured=brute_f64(e,n) if n==174 else None
                    if measured is not None:
                        assert measured==row['bridge_diagnostics']['F64']
                    pair.append(dict(variant=variant,diamond_count=count,energy=energy,
                                     direct_F64=measured,recorded_F64=row['bridge_diagnostics']['F64']))
            assert pair[0]['diamond_count']==pair[1]['diamond_count']
            records.append(dict(history=rep,n=n,variants=pair))
    (HERE/'independent-review-results.json').write_text(json.dumps({'matched_pairs':len(records),
        'small_direct_trap_checks':16,'records':records},indent=2)+'\n')
