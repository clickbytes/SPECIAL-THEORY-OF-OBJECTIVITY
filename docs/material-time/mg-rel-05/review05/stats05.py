"""Resampling by history multiplicities using archive and independently computed gaps."""
import json
from pathlib import Path
import numpy as np
from itertools import product

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'recovery05'
PAIRS=(('far','local'), ('far','control'), ('local','control'),
       ('far','far_passive'), ('local','local_passive'))


def assess(gaps):
    x=np.array([[[np.log(gaps[h,r,a]/gaps[h,r,b]) for a,b in PAIRS]
                for r in range(2)] for h in range(1,33)])
    assert np.isfinite(x).all()
    z=x.mean(axis=1)
    estimate=z.mean(axis=0)
    rng=np.random.default_rng(202612208)
    count=np.stack([np.bincount(row,minlength=32) for row in rng.choice(32,(20000,32))])
    draws=np.sort(count@z/32,axis=0)
    bands=[]
    for p in (0.005,0.995):
        k=19999*p
        i=int(k)
        bands.append(np.exp((1-(k-i))*draws[i]+(k-i)*draws[i+1]))
    signs=np.random.default_rng(202612209).choice([-1.,1.],size=(100000,32))
    hits=(np.abs(signs@z/32)+1e-14>=abs(estimate)).sum(axis=0)
    ps=(hits+1)/100001
    out={}
    for i,pair in enumerate(PAIRS):
        adjusted=min(1.,max(v*(5-j) for j,v in enumerate(sorted(ps)) if v<=ps[i]))
        bounds=[float(b[i]) for b in bands]
        decision='unresolved'
        if adjusted<=.05:
            if bounds[0]>1: decision='increase'
            if bounds[1]<1: decision='decrease'
        out['/'.join(pair)]=dict(ratio=np.exp(estimate[i]),roots=np.exp(x[:,:,i].mean(axis=0)).tolist(),
                                 interval=bounds,raw=ps[i],holm=adjusted,exceedances=int(hits[i]),
                                 decision=decision,log_deltas=z[:,i].tolist())
    return out


if __name__=='__main__':
    data=json.loads((BASE/'observations.json').read_text())
    gaps={(r['history'],r['root'],r['arm']):r['gap'] for r in data if r['g']==5}
    independent=json.loads((HERE/'verified.json').read_text())['g5']
    recomputed={k:independent['h%d_r%d_g5_%s'%k] for k in gaps}
    recorded=json.loads((BASE/'analysis.json').read_text())['primary']
    for label, source in [('recorded',gaps),('independent',recomputed)]:
        result=assess(source)
        for key,row in result.items():
            ref=recorded[key]
            assert row['decision']==ref['decision']
            print(label,key,row['ratio'],row['exceedances'],row['decision'])
            for field in ('ratio','interval','roots','log_deltas'):
                np.testing.assert_allclose(row[field],ref[field],rtol=0,
                                           atol=1e-12 if label=='recorded' else 1e-7)
            if label=='recorded':
                for field in ('raw','holm','exceedances'):
                    assert row[field]==ref[field]
        (HERE/(label+'.json')).write_text(json.dumps(result,indent=2)+'\n')
