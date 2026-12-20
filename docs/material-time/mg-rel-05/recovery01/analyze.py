"""Frozen REC01 contrasts on paired whole histories, never individual vertices."""
import hashlib
from itertools import product
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ARMS = ('control', 'topology', 'topology_passive', 'memory', 'memory_passive')
NAMES = ('topology_feedback', 'memory_feedback', 'topology_change', 'memory_change')


def inference(blocks):
    if blocks.shape != (8, 2, 4) or not np.isfinite(blocks).all():
        raise ValueError('incomplete paired histories')
    x = blocks.mean(axis=1)
    estimate = x.mean(axis=0)
    draws = np.random.default_rng(202612201).integers(8, size=(20000, 8))
    limits = np.quantile(x[draws].mean(axis=1), [.00625, .99375], axis=0)
    signs = np.array(list(product([-1, 1], repeat=8)))
    null = (x[None, :, :] * signs[:, :, None]).mean(axis=1)
    p = (abs(null) >= abs(estimate)).mean(axis=0)
    order = np.argsort(p)
    adjusted = np.empty(4)
    adjusted[order] = np.minimum(1, np.maximum.accumulate(p[order]*np.arange(4, 0, -1)))
    stats = {k:dict(mean=estimate[i], interval=limits[:, i].tolist(), p=p[i],
                    holm=adjusted[i], roots=blocks[:, :, i].mean(axis=0).tolist(),
                    histories=x[:, i].tolist(), paired_values=blocks[:, :, i].tolist())
             for i, k in enumerate(NAMES)}
    verdict = {}
    for i, name in enumerate(('topology','memory')):
        ok = all(limits[1,j] < 0 and adjusted[j] <= .05 for j in (i, i+2))
        verdict[name] = 'RECOVERY_SIGNAL' if ok else 'RECOVERY_NOT_ESTABLISHED'
    return stats, verdict


def error(row, ref, field):
    a, b = [np.asarray(r[field], dtype=float) for r in (row, ref)]
    shape = (174, 5) if field == 'anchor_volume' else (5,)
    if a.shape != shape or b.shape != shape or not np.isfinite([a,b]).all() or np.any(b <= 0):
        raise ValueError(field)
    return float(np.linalg.norm(a-b)/np.linalg.norm(b))


def analyze(rows):
    index = {(r['history'], r['root'], r['g'], r['arm']):r for r in rows}
    keys = list(product(range(1,9), (0,1), (3,4,5), ARMS))
    if len(index) != len(rows) or set(index) != set(keys):
        raise ValueError('missing or duplicate cell')
    measures = {}
    for h, root, g, arm in keys:
        row = index[h,root,g,arm]
        ref = index[h,root,g,'control']
        if row['m'] != 6**g or row['n'] != 2+4*((6**g-1)//5):
            raise ValueError('size mismatch')
        d = error(row, ref, 'anchor_volume')
        t = row['tag_mismatch']
        if (arm == 'memory_passive' or (arm == 'memory' and g == 3)) and d != 0:
            raise ValueError('memory replay changed geometry')
        if arm == 'control' and t != 0:
            raise ValueError('control mismatch')
        if g == 3 and ((arm == 'topology' and not d) or (arm == 'memory' and not t)):
            raise ValueError('undetectable initial shock')
        measures[h,root,g,arm] = dict(D=d,T=t, sampled=error(row,ref,'volume'),
                                     **{k:row[k] for k in ('gap','active_d','interface','f64')})
    blocks = []
    for h in range(1,9):
        pair = []
        for root in (0,1):
            def metric(g, arm, field):
                return measures[h,root,g,arm][field]
            contrasts = []
            for replay in (True,False):
                for arm, field in [('topology','D'),('memory','T')]:
                    baseline = metric(5,arm+'_passive',field) if replay else metric(3,arm,field)
                    contrasts.append(metric(5,arm,field)-baseline)
            pair.append(contrasts)
        blocks.append(pair)
    primary, verdict = inference(np.asarray(blocks))
    summary = {}
    for arm in ARMS:
        summary[arm] = {}
        for g in (3,4,5):
            values = [measures[h,r,g,arm] for h,r in product(range(1,9),(0,1))]
            out = {k:float(np.mean([v[k] for v in values])) if all(v[k] is not None for v in values)
                   else None for k in values[0]}
            summary[arm][g] = out
            out['fixed_T'] = summary[arm][3]['T']*216/6**g
            out['fixed_sampled'] = summary[arm][3]['sampled']*174/(2+4*((6**g-1)//5))
    return dict(primary=primary, verdict=verdict, means=summary)


if __name__ == '__main__':
    data = (HERE / 'observations.json').read_bytes()
    result = analyze(json.loads(data))
    result['input_sha256'] = hashlib.sha256(data).hexdigest()
    text = json.dumps(result, indent=2, allow_nan=False)
    (HERE / 'analysis.json').write_text(text+'\n')
    print(result['verdict'])
