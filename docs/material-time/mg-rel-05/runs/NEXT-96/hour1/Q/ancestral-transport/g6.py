"""Fresh archived-start comparison on already frozen ARC-C2 g6 continuations."""
from pathlib import Path
import csv
import hashlib
import json
import sys
import numpy as np
from reduce import HERE,LAB,reduced,verify_full,terminal_weights

C=HERE.parents[1]/'C/continuation'
sys.path.insert(0,str(C))
import kernel
from execute import streams

KEYS=['old_mean_resistance','old_mean_distance','terminal_resistance','terminal_distance']


def sha(array):
    return hashlib.sha256(array.tobytes()).hexdigest()


def main():
    rows,checks=[],[]
    with np.load(LAB/'recovery05/snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,33):
            draws=streams(h)
            record=json.loads((C/'records'/f'h{h:02d}.json').read_text())['record']
            assert record['slot_sha256']==sha(draws[0])
            # Records may carry the root list under a versioned key.
            roots=record['records']
            for root in (0,1):
                old,tags=kernel.archived(archive,h,root,3)
                original=np.asarray(old,dtype='<i4')
                graphs,tags,births=kernel.expand(old,tags,*draws)
                rr=roots[root]
                assert rr['root']==root and rr['births_sha256']==sha(births)
                for graph,arm in zip(graphs,kernel.ARMS):
                    assert rr['graph_sha256'][arm]==sha(graph)
                # Prefix slots/births are irrelevant for the reverse pass after g3.
                slots=np.r_[np.zeros(43,dtype=np.int32),draws[0]]
                bits=np.r_[np.zeros(43,dtype=np.uint8),births]
                rs,ds=terminal_weights(slots,bits,43)
                for arm,index in [('local_passive',1),('far_passive',2)]:
                    R,D=reduced(original[index],rs,ds)
                    if h in (1,12,20):
                        checks.append(dict(history=h,root=root,arm=arm,relative_error=verify_full(graphs[index],R,D)))
                    n=len(R);norm=n*(n-1)
                    rows.append(dict(history=h,root=root,arm=arm,old_mean_resistance=float(R.sum()/norm),
                                     old_mean_distance=float(D.sum()/norm),terminal_resistance=float(R[0,1]),
                                     terminal_distance=float(D[0,1])))
    assert len(rows)==128
    vals=np.array([[r[k] for k in KEYS] for r in rows]).reshape(32,2,2,4)
    logs=np.log(vals[:,:,1,:]/vals[:,:,0,:])
    blocks=logs.mean(axis=1)
    rng=np.random.default_rng(2026122052)
    bootstrap=blocks[rng.integers(32,size=(20000,32))].mean(axis=1)
    ci=np.exp(np.quantile(bootstrap,[.05/8,1-.05/8],axis=0))
    summary={k:dict(ratio=float(np.exp(blocks[:,i].mean())),ci=ci[:,i].tolist(),root_pair_increases=int((logs[:,:,i]>1e-12).sum()))
             for i,k in enumerate(KEYS)}
    with (HERE/'g6-levels.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
    (HERE/'g6-summary.json').write_text(json.dumps(dict(graphs=len(rows),full_checks=checks,summary=summary),indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
