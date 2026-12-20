"""Prespecified REC04 root-paired log-gap inference and descriptive controls."""
import hashlib
from itertools import product
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ARMS = ('control','local','far','local_passive','far_passive')
PAIRS = (('far','local'),('far','control'),('local','control'),
         ('far','far_passive'),('local','local_passive'))


def infer(blocks, seed=202612206):
    if blocks.shape != (32,2,5) or not np.isfinite(blocks).all():
        raise ValueError('incomplete paired histories')
    x = blocks.mean(axis=1)
    estimate = x.mean(axis=0)
    rng = np.random.default_rng(seed)
    means = x[rng.integers(32,size=(20000,32))].mean(axis=1)
    ci = np.quantile(means,[.005,.995],axis=0)
    rng = np.random.default_rng(seed+1)
    counts = np.zeros(5,dtype=int)
    for _ in range(100):
        signs = 2*rng.integers(2,size=(1000,32))-1
        counts += (np.abs(signs@x/32) >= abs(estimate)-1e-14).sum(axis=0)
    p = (counts+1)/100001
    order = np.argsort(p)
    adjusted = np.empty(5)
    adjusted[order] = np.minimum(1,np.maximum.accumulate(p[order]*[5,4,3,2,1]))
    report = {}
    for j,(a,b) in enumerate(PAIRS):
        direction = 'unresolved'
        if adjusted[j] <= .05:
            if ci[0,j] > 0:
                direction = 'increase'
            if ci[1,j] < 0:
                direction = 'decrease'
        report[a+'/'+b] = dict(ratio=np.exp(estimate[j]), interval=np.exp(ci[:,j]).tolist(),
            roots=np.exp(blocks[:,:,j].mean(axis=0)).tolist(),
            positive_histories=int((x[:,j]>0).sum()), exceedances=int(counts[j]),
            raw=p[j], holm=adjusted[j], decision=direction, log_deltas=x[:,j].tolist())
    return report


def analyze(rows, seed=202612206, switches=11):
    index = {(r['history'],r['root'],r['g'],r['arm']):r for r in rows}
    keys = set(product(range(1,33),(0,1),(3,4,5),ARMS))
    if len(rows) != len(keys) or set(index)!=keys:
        raise ValueError('incomplete or duplicated cells')
    for key,r in index.items():
        if (r['gap_diagnostic']['status']!='COMPUTED' or r['gap'] != r['gap_diagnostic']['gap']
                or not np.isfinite(r['gap']) or r['gap']<=0 or not 0<=r['f64']<=1):
            raise ValueError(f'unverified observation {key}')
    def matrix(g,arm,metric):
        return np.array([[index[h,r,g,arm][metric] for r in (0,1)] for h in range(1,33)])
    def diff(g,a,b):
        return np.log(matrix(g,a,'gap'))-np.log(matrix(g,b,'gap'))
    blocks = np.stack([diff(5,a,b) for a,b in PAIRS],axis=-1)
    primary = infer(blocks, seed)
    desc = {}
    for g in (3,4,5):
        desc[str(g)] = {a+'/'+b:dict(gap_ratio=np.exp(diff(g,a,b).mean()),
                         f64_difference=(matrix(g,a,'f64')-matrix(g,b,'f64')).mean())
                         for a,b in (*PAIRS,('far_passive','local_passive'),
                                     ('far_passive','control'),('local_passive','control'))}
    lengths = {}
    for arm in ('local','far'):
        d = np.array([s['distances'] for h,r in product(range(1,33),(0,1))
                      for s in index[h,r,3,arm]['switch_info']['switches']])
        if d.shape!=(64*switches,2) or (arm=='local' and (d.min()<2 or d.max()>4)) or (arm=='far' and d.min()<10):
            raise ValueError('shock mismatch')
        lengths[arm] = dict(n=d.size, median=float(np.median(d)), mean=d.mean(),
                            minimum=int(d.min()), maximum=int(d.max()))
    return dict(primary=primary, descriptive=desc, inserted_hops=lengths,
                long_enhancement=all(primary[k]['decision']=='increase' for k in ('far/local','far/control')))


if __name__ == '__main__':
    data = (HERE/'observations.json').read_bytes()
    report = analyze(json.loads(data))
    report['input_sha256'] = hashlib.sha256(data).hexdigest()
    (HERE/'analysis.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    for k,v in report['primary'].items():
        print(k,{a:b for a,b in v.items() if a!='log_deltas'})
    print(report['inserted_hops'])
