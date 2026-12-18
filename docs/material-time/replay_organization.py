"""Reproduce the exact frozen grid in a parallel schedule (ordered output)."""
import concurrent.futures
import json
from relational_organization import controls, run_cell, gate

def one(args):
    return run_cell(*args)

if __name__=="__main__":
    grid=[(n,k,r) for n in [64,128,256] for k in [4,6,8] for r in range(3)]
    ctrl=controls()
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
        cells=list(pool.map(one,grid))
    print(json.dumps(dict(schema=1,control=ctrl,cells=cells,gates=gate(cells)),sort_keys=True,indent=2,allow_nan=False))
