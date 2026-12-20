"""Descriptive sensitivity of the 128-history matched-distance result."""
from pathlib import Path
import csv
import json
import numpy as np
from scipy.stats import spearmanr

HERE=Path(__file__).resolve().parent
A=HERE.parents[1]/'A/A4r2'
BANDS=('short','middle','far')
PAIRS=((1,0),(2,1),(2,0))


def main():
    blocks=[]
    for h in range(1,129):
        record=json.loads((A/'history'/f'h{h:03d}.json').read_text())['record']
        assert record['h']==h and record['eligible'] and not record['errors']
        index={(r['root'],r['g'],r['band']):r for r in record['measurements']}
        blocks.append([[[[index[root,g,band][k] for k in ('gap','B','U','Z')] for band in BANDS] for g in (3,5,6)] for root in (0,1)])
    x=np.asarray(blocks)
    # Strict equality of integer initial Z and B across three bands for both roots.
    exact_z=(np.ptp(x[:,:,0,:,3],axis=2)==0).all(axis=1)
    exact_b=(np.ptp(x[:,:,0,:,1],axis=2)==0).all(axis=1)
    subsets=[('all',np.ones(128,bool)),('exact_Z',exact_z),('exact_B_and_Z',exact_z&exact_b)]
    rows=[]
    for index,(name,mask) in enumerate(subsets):
        n=int(mask.sum())
        if not n:continue
        rng=np.random.default_rng(2026122053+index)
        indices=rng.integers(n,size=(20000,n))
        for gindex,g in enumerate((3,5,6)):
            for a,b in PAIRS:
                block=x[mask,:,gindex,a,:];control=x[mask,:,gindex,b,:]
                logs=np.log(block[:,:,0]/control[:,:,0])
                paired=logs.mean(axis=1)
                interval=np.exp(np.quantile(paired[indices].mean(axis=1),[.025,.975]))
                rows.append(dict(subset=name,n=n,g=g,ratio=BANDS[a]+'/'+BANDS[b],
                                 estimate=float(np.exp(paired.mean())),marginal_low=float(interval[0]),marginal_high=float(interval[1]),
                                 positive_histories=int((paired>0).sum()),root0=float(np.exp(logs[:,0].mean())),
                                 root1=float(np.exp(logs[:,1].mean())),delta_B=float((block[:,:,1]-control[:,:,1]).mean()),
                                 delta_U=float((block[:,:,2]-control[:,:,2]).mean())))
    diagnostics={}
    for a,b in PAIRS:
        block=x[:,:,2,a,:];control=x[:,:,2,b,:]
        log=np.log(block[:,:,0]/control[:,:,0]).ravel()
        du=(block[:,:,2]-control[:,:,2]).ravel()
        eq=((block[:,:,1]==control[:,:,1])&(block[:,:,3]==control[:,:,3])).ravel()
        diagnostics[BANDS[a]+'/'+BANDS[b]]=dict(spearman=float(spearmanr(log,du).statistic),
                                     same_B_Z_current=int(eq.sum()),same_B_Z_direction=int((log[eq]>0).sum()))
    with (HERE/'subgroups.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');writer.writeheader();writer.writerows(rows)
    result=dict(counts={name:int(mask.sum()) for name,mask in subsets},diagnostics=diagnostics)
    (HERE/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
