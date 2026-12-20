"""Estimate arm-wise log-gap and F64 means on fresh paired histories."""
from pathlib import Path
import json
import sys
from unittest.mock import patch
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from recovery01 import experiment as rec
from engine08.verified import verified_gap

NAMES = ['topology_log_gap','topology_f64','memory_log_gap','memory_f64']


def generate():
    with patch.object(rec,'NS',0x52564333), patch.object(rec,'shifted_gap',verified_gap):
        for h in range(1,33):
            for root in (0,1):
                for row in rec.simulate(h, root, {}):
                    yield {k:row[k] for k in ('history','root','g','arm','n','m','f64','gap',
                                               'gap_diagnostic','edges_sha256','tags_sha256')}


def analyze(rows):
    index = {(r['history'], r['root'], r['g'], r['arm']):r for r in rows}
    keys = [(h,r,g,a) for h in range(1,33) for r in (0,1) for g in (3,4,5) for a in rec.ARMS]
    if set(keys) != set(index) or len(keys) != len(rows):
        raise ValueError('incomplete or duplicate cells')
    for row in rows:
        if (row['gap_diagnostic']['status'] != 'COMPUTED' or not row['gap']
                or not np.isfinite(row['gap']) or row['gap'] <= 0 or not 0 <= row['f64'] <= 1):
            raise ValueError('unverified metric')
    def fields(g, a):
        def metrics(h,r):
            row = index[h,r,g,a]
            return [np.log(row['gap']), row['f64']]
        return np.array([[metrics(h,r) for r in (0,1)] for h in range(1,33)])
    summaries = {}
    for g in (3,4,5):
        summaries[g] = {}
        for arm in rec.ARMS:
            diff = fields(g,arm)-fields(g,'control')
            gap, f64 = diff.mean(axis=(0,1))
            summaries[g][arm] = dict(gap_ratio=np.exp(gap), f64_difference=f64)
    paired = np.concatenate([fields(5,a)-fields(5,'control') for a in ('topology','memory')],axis=2)
    x = paired.mean(axis=1)
    estimate = x.mean(axis=0)
    rng = np.random.default_rng(202612204)
    sampled = x[rng.integers(32,size=(20000,32))].mean(axis=1)
    ci = np.quantile(sampled,[.00625,.99375],axis=0)
    rng = np.random.default_rng(202612205)
    # At g5 F64 is an integer vertex count divided by 6222. Retain
    # exact ties after summing the two roots in each history.
    scaled = x[:,1::2]*(2*6222)
    if not np.allclose(scaled,np.rint(scaled),atol=1e-8,rtol=0):
        raise ValueError('invalid F64 lattice')
    integer = np.rint(scaled).astype(np.int64)
    count = np.zeros(4,dtype=int)
    for _ in range(100):
        signs = 2*rng.integers(2,size=(1000,32))-1
        exceed = np.abs((signs[:,:,None]*x).mean(axis=1)) >= abs(estimate)
        exceed[:,1::2] = np.abs(signs@integer) >= np.abs(integer.sum(axis=0))
        count += exceed.sum(axis=0)
    p = (1+count)/100001
    order = np.argsort(p)
    adj = np.empty(4)
    adj[order] = np.minimum(1,np.maximum.accumulate(p[order]*[4,3,2,1]))
    primary = {}
    for i, name in enumerate(NAMES):
        transform = np.exp if i%2 == 0 else np.asarray
        primary[name] = dict(estimate=float(transform(estimate[i])), interval=transform(ci[:,i]).tolist(),
                             roots=transform(paired.mean(axis=0)[:,i]).tolist(),
                             p=p[i], holm=adj[i], shift=bool(adj[i]<=.05 and ci[0,i]*ci[1,i]>0))
    return dict(primary=primary, by_generation=summaries, log_gap_and_f64_deltas=x.tolist())


if __name__ == '__main__':
    rows = list(generate())
    for name,obj in [('observations',rows), ('analysis',analyze(rows))]:
        tmp = HERE/(name+'.tmp')
        tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
        tmp.replace(HERE/(name+'.json'))
