"""Resume the unavailable large random projectors without recomputing saved rows."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse import diags, eye
import run as core
import grammar_spectral as gs

HERE=Path(__file__).resolve().parent


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--budget',type=float,required=True)
    args=p.parse_args()
    started=time.monotonic()
    target=HERE/'projector-retry.json'
    data=json.loads(target.read_text()) if target.exists() else {'rows':[]}
    done={tuple(row['key']) for row in data['rows']}
    rows=json.loads((HERE/'results.json').read_text())['rows']
    def save():
        data['elapsed_seconds']=time.monotonic()-started
        data['hashes']={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('run.py','retry_projectors.py','PROTOCOL.md')}
        tmp=target.with_suffix('.tmp')
        tmp.write_text(json.dumps(gs.serial(data),allow_nan=False))
        tmp.replace(target)
    for row in rows:
        name,schedule,rep,generation,_=row['key']
        if schedule!='random' or generation!=6 or row.get('modes',{}).get('status') not in ('PENDING','UNVERIFIED') or tuple(row['key']) in done:
            continue
        if time.monotonic()-started>=args.budget:
            data['stopped_before']=row['key']
            save()
            return
        model=1 if name=='D' else 2
        n=2;edges=[(0,1)]
        generator=core.rng(model,rep,0)
        while len(edges)<6**generation:
            n=core.step(edges,n,core.GADGETS[name][0],generator)
        _,degree=core.adjacency(edges,n)
        graph,_=core.random_graph(degree,core.rng(model,rep,400+generation))
        assert graph is not None
        observed=hashlib.sha256(np.asarray(sorted(core.canonical(*e) for e in graph),dtype='<i8').tobytes()).hexdigest()
        assert observed==row['graph_sha256']
        A,degree=core.adjacency(graph,n)
        inv=diags(1/np.sqrt(degree));L=(eye(n)-inv@A@inv).tocsr()
        _,masks=core.bridges(A,degree)
        row['modes']=core.projectors(L,A,degree,masks,model+2,rep,generation)
        data['rows'].append(row)
        save()
        print(row['key'],flush=True)


if __name__=='__main__':main()
