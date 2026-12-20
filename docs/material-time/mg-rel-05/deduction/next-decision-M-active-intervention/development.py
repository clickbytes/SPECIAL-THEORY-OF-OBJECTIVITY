"""Benchmark one-block selection exclusively on known archived g3 controls."""
import argparse
import json
from pathlib import Path
import numpy as np
from selection_single import select,graph_from
HERE=Path(__file__).resolve().parent
archive=HERE.parents[1]/'recovery05/snapshots.npz'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--length-only',action='store_true')
    args=parser.parse_args()
    rows=[]
    with np.load(archive) as z:
        for h in range(1,9):
            for r in (0,1):
                prefix=f'h{h}_r{r}_g3_control_'
                g=graph_from(z[prefix+'edges'],z[prefix+'tags'])
                _,info=select(g,[0x4d334160,h,r],20000,not args.length_only)
                rows.append(dict(history=h,root=r,**info))
    print(json.dumps(rows,indent=2))

if __name__=='__main__':
    main()
