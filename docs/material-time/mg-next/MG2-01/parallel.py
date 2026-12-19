"""Operational shard of the generation-6 matrix, same model and seed streams."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import run as core
import grammar_spectral as gs

HERE=Path(__file__).resolve().parent


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--subsets',nargs='+',required=True,choices=['D-random','T-random','D-extra','T-extra','path'])
    parser.add_argument('--output',required=True)
    parser.add_argument('--budget',type=float,required=True)
    args=parser.parse_args()
    output=HERE/args.output
    prior=json.loads((HERE/'results.json').read_text())
    data=json.loads(output.read_text()) if output.exists() else dict(rows=[],subsets=args.subsets)
    done={tuple(x['key']) for x in prior['rows']+data['rows']}
    started=time.monotonic()
    def save():
        data['elapsed_seconds']=time.monotonic()-started
        data['code_sha256']={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('run.py','parallel.py','PROTOCOL.md')}
        data['command']='OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python parallel.py --subsets '+' '.join(args.subsets)+' --output '+args.output+' --budget '+str(args.budget)
        temp=output.with_suffix('.tmp')
        temp.write_text(json.dumps(gs.serial(data),allow_nan=False))
        temp.replace(output)
    def measure(key,edges,n,model,rep,**extra):
        if tuple(key) in done:return
        if time.monotonic()-started>=args.budget:
            data['stopped_before']=key
            save()
            raise TimeoutError
        row=dict(key=key,**extra)
        if edges is None:
            row['status']='BLOCKED'
        else:
            row.update(core.measure(edges,n,model,rep,6))
        data['rows'].append(row)
        done.add(tuple(key))
        save()
        print(key,flush=True)
    try:
        for subset in args.subsets:
            if subset=='path':
                n=37326
                measure(['P','path',0,6,0],[(i,i+1) for i in range(n-1)],n,5,0)
                continue
            name,kind=subset.split('-')
            model=1 if name=='D' else 2
            for rep in ([*range(31,37)] if kind=='random' else [0,*range(31,37)]):
                generator=core.rng(model,rep,0)
                edges=[(0,1)]
                n=2
                while len(edges)<6**6:
                    if rep==0:edges,n=core.sync(edges,n,core.GADGETS[name][0])
                    else:n=core.step(edges,n,core.GADGETS[name][0],generator)
                if kind=='random':
                    key=[name,'random',rep,6,0]
                    if tuple(key) not in done:
                        _,degree=core.adjacency(edges,n)
                        graph,info=core.random_graph(degree,core.rng(model,rep,406))
                        measure(key,graph,n,model+2,rep,random_control=info)
                else:
                    perturb=core.Perturbation(edges,n,core.rng(model,rep,16))
                    for fraction in (0,.02,.1,.25):
                        info=perturb.advance(fraction)
                        key=[name,'sync' if rep==0 else 'async',rep,6,fraction]
                        measure(key,perturb.edges if info['reached'] else None,n,model,rep,perturbation=info)
    except TimeoutError:
        return
    data['status']='COMPUTED'
    save()


if __name__=='__main__':main()
