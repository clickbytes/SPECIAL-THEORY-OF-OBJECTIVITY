"""Secondary paired comparisons on the fixed REC04 and REC05 archives."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
sys.path.insert(0, str(LAB))
from recovery04.analysis import infer, PAIRS

NAMES = ('gap_ratio', 'bridge_fraction_difference', 'f64_difference',
         'unavoidable_difference', 'ratio_of_ratios')


def cut_volumes(edges):
    """Integer stationary volumes of smaller sides, via subtree boundary counts."""
    n = 1 + int(edges.max())
    adjacency = [[] for _ in range(n)]
    for u, v in edges.tolist():
        adjacency[u].append(v)
        adjacency[v].append(u)
    # Iterative DFS. Each non-tree edge has an ancestor and a descendant.
    order = [0]
    parent = [-1]*n
    stack = [(0, iter(adjacency[0]))]
    disc = [-1]*n
    disc[0] = 0
    boundary = [0]*n
    while stack:
        u, neighbors = stack[-1]
        v = next(neighbors, None)
        if v is None:
            stack.pop()
        elif disc[v] < 0:
            parent[v] = u
            disc[v] = len(order)
            order.append(v)
            stack.append((v, iter(adjacency[v])))
        elif v != parent[u] and disc[v] < disc[u]:
            boundary[u] += 1
            boundary[v] -= 1
    assert len(order) == n
    volume = list(map(len, adjacency))
    cuts = []
    for u in order[:0:-1]:
        assert boundary[u] >= 0
        if not boundary[u]:
            cuts.append(min(volume[u], 2*len(edges)-volume[u]))
        p = parent[u]
        volume[p] += volume[u]
        boundary[p] += boundary[u]
    assert volume[0] == 2*len(edges) and boundary[0] == 0
    return sorted(cuts)


def change(local, far):
    """Check inertia using only rows/columns incident to the symmetric difference."""
    def undirected(e):
        return {tuple(sorted(pair)) for pair in e.tolist()}
    a, b = undirected(local), undirected(far)
    assert len(a) == len(b) == len(local) == len(far)
    degree = np.bincount(local.ravel())
    assert np.array_equal(degree, np.bincount(far.ravel()))
    idx = {v: i for i,v in enumerate(sorted({x for edge in a^b for x in edge}))}
    diff = np.zeros((len(idx),len(idx)))
    for u, v in a^b:
        diff[idx[u],idx[v]] = diff[idx[v],idx[u]] = (1 if (u,v) in a else -1)
    # Positive diagonal congruence by D^{-1/2} leaves inertia unchanged.
    ev = np.linalg.eigvalsh(diff)
    return dict(replaced=len(a-b), touched=len(idx),
                positive=int(sum(ev>1e-8)), negative=int(sum(ev < -1e-8)))


def analyze(design):
    path = LAB/f'recovery0{design}'
    rows = json.loads((path/'observations.json').read_text())
    index = {(r['history'],r['root'],r['g'],r['arm']):r for r in rows}
    assert len(rows) == len(index) == 960
    levels, shifts = [], []
    with np.load(path/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,33):
            for root in (0,1):
                for g in (3,4,5):
                    key = f'h{h}_r{root}_g{g}_'
                    for field in ('births','tags','slots'):
                        reference = archive[key+'control_'+field]
                        for arm in ('local_passive','far_passive'):
                            assert np.array_equal(reference,archive[key+arm+'_'+field])
                    for replay in (False, True):
                        metrics, graphs = [], []
                        for kind in ('local','far'):
                            arm = kind+('_passive' if replay else '')
                            r = index[h,root,g,arm]
                            edges = archive[key+arm+'_edges']
                            assert r['edges_sha256'] == hashlib.sha256(edges.tobytes()).hexdigest()
                            assert r['m'] == len(edges) == 6**g
                            graphs.append(edges)
                            cuts = cut_volumes(edges)
                            assert len(cuts) == r['bridge_count']
                            p = np.asarray(cuts)/(2*r['m'])
                            vals = dict(gap=r['gap'], bridge_fraction=len(p)/r['m'],
                                        f64=r['f64'], unavoidable=float(2*p@(1-p)),
                                        largest=float(max(p,default=0)))
                            metrics.append(vals)
                            levels.append(dict(history=h,root=root,g=g,arm=arm,**vals))
                        local, far = metrics
                        pair = dict(history=h,root=root,g=g,mode='passive' if replay else 'active',
                                    log_gap=float(np.log(far['gap']/local['gap'])),
                                    **{k: far[k]-local[k] for k in local if k!='gap'})
                        if replay:
                            diff = change(*graphs)
                            if design == 5:
                                assert diff['replaced'] == 20
                                assert max(diff['positive'],diff['negative']) <= 10
                            pair.update(diff)
                        shifts.append(pair)
    for name, table in [('levels',levels),('contrasts',shifts)]:
        with (HERE/f'rec0{design}-{name}.csv').open('w',newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in table for k in r)),
                                    lineterminator='\n')
            writer.writeheader()
            writer.writerows(table)
    summary = {}
    for g in (3,4,5):
        stage = {}
        for arm in ('local','far','local_passive','far_passive'):
            take = [r for r in levels if r['g']==g and r['arm']==arm]
            assert len(take)==64
            stage[arm] = {k:float(np.mean([r[k] for r in take]))
                          for k in ('bridge_fraction','f64','unavoidable','largest')}
        for mode in ('active','passive'):
            take = [r for r in shifts if r['g']==g and r['mode']==mode]
            stage[mode+'_gap_ratio'] = float(np.exp(np.mean([r['log_gap'] for r in take])))
        for field in ('replaced','positive','negative','touched'):
            stage[field] = [min(r[field] for r in take),max(r[field] for r in take)]
        summary[g] = stage
    x = np.array([[r[k] for k in ('log_gap','bridge_fraction','f64','unavoidable')]
                  for r in shifts if r['mode']=='passive']).reshape(32,2,3,4)
    contrasts = np.concatenate((x[:,:,2,:], x[:,:,2,:1]-x[:,:,0,:1]),axis=2)
    result = infer(contrasts,2026122000+10*design)
    output = {}
    for j,key in enumerate(NAMES):
        r = result['/'.join(PAIRS[j])]
        # infer exponentiates every column. Restore native additive scales.
        scale = np.log if j in (1,2,3) else np.asarray
        output[key] = dict(estimate=float(scale(r['ratio'])), interval=scale(r['interval']).tolist(),
                           roots=scale(r['roots']).tolist(),raw=r['raw'],holm=r['holm'],
                           positive_histories=r['positive_histories'])
    return dict(descriptive=summary,paired=output)


if __name__ == '__main__':
    data = {f'REC0{d}':analyze(d) for d in (4,5)}
    (HERE/'bridges.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
