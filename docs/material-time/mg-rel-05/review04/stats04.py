"""Audit log-gap ratios with multinomial counts and sign patterns."""
from pathlib import Path
import math
import json
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent/'recovery04'
PAIRS = [('far','local'),('far','control'),('local','control'),
         ('far','far_passive'),('local','local_passive')]


def assess(x):
    assert x.shape==(32,2,5) and np.isfinite(x).all()
    z = x.sum(axis=1)/2.
    estimate = z.mean(axis=0)
    choices = np.random.default_rng(202612206).choice(32,(20000,32))
    multiplicities = np.stack([(choices==i).sum(axis=1) for i in range(32)],axis=1)
    draws = (multiplicities@z)/32
    # Linear interpolation of quantiles at ranks p*(n-1).
    ordered = np.sort(draws,axis=0)
    ci = []
    for p in (.005,.995):
        rank = p*(len(draws)-1)
        lo = int(rank)
        ci.append(ordered[lo]+(rank-lo)*(ordered[lo+1]-ordered[lo]))
    signs = np.random.default_rng(202612207).choice([-1.,1.],size=(100000,32))
    hits = (np.abs(signs@z/32)+1e-14>=abs(estimate)).sum(axis=0)
    p = (hits+1)/100001
    result = []
    for j in range(5):
        holm = min(1.,max(v*(5-i) for i,v in enumerate(sorted(p)) if v<=p[j]))
        limits = np.exp([ci[0][j],ci[1][j]]).tolist()
        result.append(dict(pair=PAIRS[j], ratio=math.exp(estimate[j]),
                           roots=np.exp(x[:,:,j].mean(axis=0)).tolist(),
                           interval=limits, hits=int(hits[j]), raw=float(p[j]), holm=float(holm),
                           shifted=bool((limits[1]<1 or limits[0]>1) and holm<=.05)))
    return result


def estimate_cells(data):
    a = {(r['history'],r['root'],r['arm']):r['gap'] for r in data if r['g']==5}
    assert len(a)==320 and len(data)==960
    return np.array([[[math.log(a[h,r,x]/a[h,r,y]) for x,y in PAIRS]
                     for r in (0,1)] for h in range(1,33)])


if __name__ == '__main__':
    data = json.loads((BASE/'observations.json').read_text())
    x = estimate_cells(data)
    result = assess(x)
    ref = json.loads((BASE/'analysis.json').read_text())['primary']
    for i, row in enumerate(result):
        a = ref['/'.join(row['pair'])]
        assert row['hits'] == a['exceedances']
        for k in ('ratio','interval','roots','raw','holm'):
            np.testing.assert_allclose(row[k],a[k],rtol=0,atol=1e-12)
        np.testing.assert_allclose(x[:,:,i].mean(axis=1),a['log_deltas'],rtol=0,atol=1e-12)
        decision = ('increase' if row['ratio']>1 else 'decrease') if row['shifted'] else 'unresolved'
        assert decision == a['decision']
    print(result)
    (HERE/'statistics.json').write_text(json.dumps(result,indent=2)+'\n')
