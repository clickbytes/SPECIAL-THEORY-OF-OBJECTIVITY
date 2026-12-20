"""Descriptive active versus passive decomposition on archived REC04/05 graphs."""
import csv
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
CUTS = (1e-7, 0.001, 0.01, 0.05, 0.10)


def key(h, root, g, arm):
    return f'h{h}_r{root}_g{g}_{arm}'


def edge_keys(edges):
    """Undirected set on actual vertex IDs. Ignore array ordering and orientation."""
    a, b = edges.astype(np.int64).T
    return (np.minimum(a,b) << 32) + np.maximum(a,b)


def neighbor_bits(edges, tags, slot):
    u,v = edges[slot]
    x,y = edges.T
    mask = (x==u)|(x==v)|(y==u)|(y==v)
    mask[slot] = False
    order = np.lexsort((y[mask],x[mask]))
    return ''.join(map(str,tags[mask][order]))


def first_change(control, shocked, slots, births, first):
    # Reconstruct the common prefix from archived g3, without new random draws.
    if first is None:
        return None, '', ''
    assert 43 <= first < len(slots)
    states = []
    for source in (control, shocked):
        e = np.empty((1+5*first,2),dtype=int)
        e[:216] = source['edges']
        states.append(e)
    tags = np.empty(1+5*first,dtype=int)
    tags[:216] = control['tags']
    for i in range(43, first):
        j, end = slots[i], 5*i
        a,b,c,d = range(2+4*i,6+4*i)
        for e in states:
            u,v = e[j]
            e[j] = e[end]
            e[end:end+6] = ([(u,a),(a,b),(b,d),(a,c),(c,d),(d,v)] if births[i]
                            else [(u,a),(a,v),(a,b),(b,c),(c,d),(d,b)])
        tags[j] = tags[end]
        tags[end:end+6] = births[i]
    before, after = (neighbor_bits(e,tags,slots[first]) for e in states)
    assert before != after
    p,q = (Fraction(bits.count('1'),len(bits)) for bits in (before,after))
    return float((q-p)*Fraction(3,8)),before,after


def compare(active, passive, control, ga, gp):
    for graph in (active,passive):
        np.testing.assert_array_equal(graph['slots'],control['slots'])
    for field in ('tags','births'):
        np.testing.assert_array_equal(passive[field],control[field])
    ea,ep = (edge_keys(g['edges']) for g in (active,passive))
    lost = len(np.setdiff1d(ea,ep,assume_unique=True))
    assert len(ea)==len(ep)
    changed = np.flatnonzero(active['births']!=passive['births'])
    assert 0<ga<1 and 0<gp<1
    log = float(np.log(ga/gp))
    if not lost:
        assert abs(log)<1e-7
    return dict(lost_edges=lost,
                slot_edges_changed=int(np.count_nonzero(np.any(active['edges']!=passive['edges'],axis=1))),
                tags_changed=int(np.count_nonzero(active['tags']!=passive['tags'])),
                births_changed=len(changed),first_birth_index=int(changed[0]) if len(changed) else None,
                active_gap=ga,passive_gap=gp,log_ratio=log)


def gather(code):
    src = BASE/f'recovery{code}'
    data = json.loads((src/'observations.json').read_text())
    rows = {key(r['history'],r['root'],r['g'],r['arm']):r for r in data}
    assert len(rows)==len(data)==960
    with np.load(src/'snapshots.npz',allow_pickle=False) as archive:
        def read(k):
            snap = {name:archive[k+'_'+name] for name in ('slots','births','tags','edges')}
            for field in ('tags','edges'):
                assert hashlib.sha256(snap[field].tobytes()).hexdigest()==rows[k][field+'_sha256']
            return snap
        for h,r in product(range(1,33),range(2)):
            initial = {}
            for g in (3,4,5):
                control = read(key(h,r,g,'control'))
                if g==3:
                    initial['control'] = control
                for arm in ('local','far'):
                    k = key(h,r,g,arm)
                    act, pas = read(k),read(k+'_passive')
                    out = compare(act,pas,control,rows[k]['gap'],rows[k+'_passive']['gap'])
                    if g==3:
                        initial[arm] = act
                        assert not any(out[f] for f in ('lost_edges','slot_edges_changed','tags_changed','births_changed'))
                    delta, before, after = first_change(initial['control'],initial[arm],control['slots'],
                                         control['births'],out['first_birth_index'])
                    yield dict(design='REC'+code,h=h,root=r,arm=arm,g=g,**out,first_delta_p=delta,
                               control_neighbor_bits=before,active_neighbor_bits=after)


def cancellation(x):
    # x rows are histories, columns are the two coupled roots.
    total = np.abs(x).mean()
    paired = np.abs(x.mean(axis=1)).mean()
    signed = abs(x.mean())
    return dict(mean_abs_log=float(total), mean_abs_paired_log=float(paired),
                cancelled_within=float((total-paired)/total) if total>1e-7 else None,
                cancelled_across=float((paired-signed)/total) if total>1e-7 else None)


def summarize(records):
    rows = {(d['h'],d['root']):d for d in records}
    assert len(rows)==len(records)==64
    x = np.array([[rows[h,r]['log_ratio'] for r in (0,1)] for h in range(1,33)])
    y = x.mean(axis=1)
    peak = max(records,key=lambda d:abs(d['log_ratio']))
    return dict(n=len(records), histories=len(y),
                exact={f:sum(d[f]==0 for d in records)
                       for f in ('lost_edges','slot_edges_changed','tags_changed','births_changed')},
                first_equal_probability=sum(d['first_delta_p']==0 for d in records),
                mean_tags_changed=float(np.mean([d['tags_changed'] for d in records])),
                divergence_fraction=float(np.mean([d['tags_changed']/(6**d['g']) for d in records])),
                ratio=float(np.exp(x.mean())), **cancellation(x),
                quantiles_abs_log=np.quantile(abs(x),[.5,.9,.95,1]).tolist(),
                peak=[peak['h'],peak['root'],float(np.exp(peak['log_ratio']))],
                counts={str(c):dict(positive=int((x>c).sum()),negative=int((x< -c).sum()),
                            histories_any=int(np.any(abs(x)>c,axis=1).sum()),
                            histories_both=int(np.all(abs(x)>c,axis=1).sum()),
                            histories_mean=int((abs(y)>c).sum())) for c in CUTS})


def main():
    records = [row for code in ('04','05') for row in gather(code)]
    out = {}
    for design,arm,g in product(('REC04','REC05'),('local','far'),(3,4,5)):
        subset = [d for d in records if (d['design'],d['arm'],d['g'])==(design,arm,g)]
        out[f'{design}_{arm}_g{g}'] = summarize(subset)
    with (HERE/'aligned.csv').open('w',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=list(records[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)
    (HERE/'summary.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
