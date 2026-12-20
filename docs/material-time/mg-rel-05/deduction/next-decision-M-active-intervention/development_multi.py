"""Archived-only benchmark of sequential matched delta optimization."""
import json
from pathlib import Path
import numpy as np
from selection import select
from selection_single import graph_from
HERE=Path(__file__).resolve().parent

def main():
    rows=[]
    with np.load(HERE.parents[1]/'recovery05/snapshots.npz') as z:
        for h in range(1,9):
            for r in (0,1):
                prefix=f'h{h}_r{r}_g3_control_'
                g=graph_from(z[prefix+'edges'],z[prefix+'tags'])
                _,info=select(g,[0x4d334161,h,r],20000,5)
                rows.append(dict(history=h,root=r,**info))
    print(json.dumps(rows,indent=2))

if __name__=='__main__':
    main()
