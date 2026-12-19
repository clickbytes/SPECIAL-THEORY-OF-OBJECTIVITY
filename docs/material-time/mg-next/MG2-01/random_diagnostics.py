"""Checkpoint g6 D random diagnostics before the expensive eigenprojectors."""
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
    begin=time.monotonic()
    path=HERE/'D-random-shard.json'
    data=json.loads(path.read_text()) if path.exists() else {'rows':[]}
    done={tuple(x['key']):x for x in data['rows']}
    existing={tuple(x['key']) for x in json.loads((HERE/'results.json').read_text())['rows']}
    def save():
        data['elapsed_seconds']=time.monotonic()-begin
        data['hashes']={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('run.py','random_diagnostics.py','PROTOCOL.md')}
        tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(gs.serial(data),allow_nan=False))
        tmp.replace(path)
    for phase in ('geometry','projectors'):
        for rep in range(31,37):
            key=['D','random',rep,6,0]
            if tuple(key) in existing:continue
            if time.monotonic()-begin>=args.budget:
                data['stopped_before']=[phase,key]
                save()
                return
            if phase=='geometry' and tuple(key) in done:continue
            if phase=='projectors' and done[tuple(key)].get('status')=='BLOCKED':continue
            if phase=='projectors' and done[tuple(key)].get('modes',{}).get('status')!='PENDING':continue
            edges=[(0,1)]
            n=2
            generator=core.rng(1,rep,0)
            while len(edges)<6**6:
                n=core.step(edges,n,core.GADGETS['D'][0],generator)
            _,degree=core.adjacency(edges,n)
            edges,info=core.random_graph(degree,core.rng(1,rep,406))
            if edges is None:
                row=dict(key=key,status='BLOCKED',random_control=info)
                data['rows'].append(row)
                done[tuple(key)]=row
                save()
                continue
            A,degree=core.adjacency(edges,n)
            inv=diags(1/np.sqrt(degree));L=(eye(n)-inv@A@inv).tocsr()
            bridge,masks=core.bridges(A,degree)
            if phase=='geometry':
                row=dict(key=key,random_control=info,n=n,edge_count=len(edges),
                         degree_histogram=np.bincount(degree.astype(int)).tolist(),
                         graph_sha256=hashlib.sha256(np.asarray(sorted(core.canonical(*e) for e in edges),dtype='<i8').tobytes()).hexdigest(),
                         geometry=core.distance_and_diffusion(A,degree,3,rep,6),bridges=bridge,
                         spectrum=core.spectrum(L,degree,3,rep,6),modes=dict(status='PENDING',reason='random eigenprojectors checkpointed after geometry and spectral diagnostics'))
                data['rows'].append(row)
                done[tuple(key)]=row
            else:
                done[tuple(key)]['modes']=core.projectors(L,A,degree,masks,3,rep,6)
            save()
            print(phase,key,flush=True)


if __name__=='__main__':main()
