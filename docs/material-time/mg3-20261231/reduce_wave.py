"""Condense all signed Bloch diagnostics. Use only complete sizes."""
import json
import sys
import numpy as np
from pathlib import Path
print("L phase mean_random_max_error max_abs_error max_residual min_gap worst_translation_range")
for n in map(int,sys.argv[1:]):
    block=[json.loads(line) for line in Path("wave-%d.jsonl"%n).read_text().splitlines()]
    assert [b['rep'] for b in block]==[-2,-1,*range(24,32)]
    w=np.array([b['rows'] for b in block]).reshape((10,3,4,3,7))
    assert np.all(w[:, :, :, :,0]==np.array([.125,.5,1.5])[None,:,None,None])
    err=np.max(abs(w[:,:,:,:,4]),axis=(2,3))
    for j in range(3):
        v=w[0,j,:,:,3]
        print(n,w[0,j,0,0,0],*(f'{x:.9g}' for x in
              [np.mean(err[2:,j]),np.max(err[:,j]),w[:,j,:,:,6].max(),
               w[:,j,:,:,5].min(),np.max(np.ptp(v,axis=1)/np.mean(v,axis=1))]))
    print("small twist within 1%",int(np.sum(err[:,0]<.01)),"/10", "endpoints improved",int(np.sum(err[:,0]<err[:,2])),"/10")
    print("mean random speed ranges by phase", *("%.8g"%x for x in
          np.mean(np.max(np.ptp(w[2:,:,:,:,3],axis=3)/np.mean(w[2:,:,:,:,3],axis=3),axis=2),axis=0)))
