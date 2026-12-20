"""Audit REC04 without importing its generator, spectral solver or analysis."""
from collections import Counter
import json
from pathlib import Path
import sys
import hashlib

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
BASE = HERE.parent/'recovery04'
sys.path.insert(0,str(HERE.parent/'recovery_review01'))
from audit import adj, traps
from rec02_check import Network


def gap(a):
    """Degree-inner-product block inverse iteration with constant deflation."""
    degree = a.getnnz(axis=1).astype(float)
    assert np.all(degree>0)
    lap = sparse.diags(degree)-a
    inv = splu((lap+sparse.diags(1e-7*degree)).tocsc(),permc_spec='MMD_AT_PLUS_A')
    sqrt = np.sqrt(degree)[:,None]
    x = np.random.default_rng(4332).normal(size=(a.shape[0],5))
    for iteration in range(1,151):
        x -= (degree@x)/degree.sum()
        v = np.linalg.qr(sqrt*x,mode='reduced')[0]/sqrt
        w, rotation = np.linalg.eigh(v.T@(lap@v))
        z = v@rotation[:,0]
        residual = np.linalg.norm((lap@z-w[0]*degree*z)/sqrt[:,0])
        if residual < min(1e-11, w[0]*1e-6):
            assert abs(degree@z)/np.sqrt(degree.sum()) < 1e-10
            return float(w[0]), float(residual), iteration
        x = inv.solve(degree[:,None]*v)
    raise AssertionError('no convergence')


def distances(edges):
    return shortest_path(adj(edges,174),method='FW',directed=False,unweighted=True)



def eligible(original, arm, dist, order):
    """Filter candidates using BFS connectivity and original vertex distances."""
    assert arm in ('local','far')
    edges = [tuple(e) for e in original.tolist()]
    unused = set(range(len(edges)))
    selected = []
    for rank, (i,j,rev) in enumerate(order,1):
        if not {i,j} <= unused:
            continue
        a,b = edges[i]
        c,d = edges[j][::-1] if rev else edges[j]
        if len({a,b,c,d})<4:
            continue
        lengths = [int(dist[a,d]),int(dist[c,b])]
        if not all(2<=v<=4 if arm=='local' else v>=10 for v in lengths):
            continue
        tmp = edges.copy()
        tmp[i],tmp[j] = (a,d),(c,b)
        if len(set(map(frozenset,tmp))) != len(tmp):
            continue
        links = [[] for _ in range(174)]
        for u,v in tmp:
            links[u].append(v)
            links[v].append(u)
        queue, seen = [0], {0}
        for u in queue:
            for v in links[u]:
                if v not in seen:
                    queue.append(v)
                    seen.add(v)
        if len(seen)!=174:
            continue
        selected.append(dict(slots=[i,j], reverse_second=rev, priority_rank=rank,
                             removed=[list(edges[i]),list(edges[j])],
                             added=[list(tmp[i]),list(tmp[j])], distances=lengths))
        edges = tmp
        unused.difference_update((i,j))
        if len(selected)==11:
            break
    assert len(selected)==11 and len(unused)==194
    assert np.array_equal(np.bincount(original.ravel()),np.bincount(np.ravel(edges)))
    return edges, dict(switches=selected,trials=selected[-1]['priority_rank'])


def shock(control, edges):
    net = Network(0)
    net.edges = edges.copy()
    net.bits = control.bits.copy()
    net.value = dict(zip(net.edges,control.tags()))
    net.links = [set() for _ in range(174)]
    for edge in net.edges:
        for i in edge:
            net.links[i].add(edge)
    return net


def draw(h,s):
    return np.random.Generator(np.random.PCG64([0x52564334,h,s]))


def verify():
    import itertools
    data = json.loads((BASE/'observations.json').read_text())
    records = {(r['history'],r['root'],r['g'],r['arm']):r for r in data}
    assert len(records)==len(data)==960
    pairs = [(i,j,k) for i,j in itertools.combinations(range(216),2) for k in (0,1)]
    lengths = {'far':Counter(),'local':Counter()}
    errors = []
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,33):
            order = [pairs[i] for i in draw(h,5).permutation(len(pairs))]
            for root in (0,1):
                streams = [draw(h,i) for i in range(4)]
                base = Network(root)
                nets = {'control':base}
                info = {'control':None}
                slots = []
                for g in (3,4,5):
                    while len(slots) < (6**g-1)//5:
                        slot = int(streams[0].integers(1+5*len(slots)))
                        slots.append(slot)
                        choices = [stream.random() for stream in streams[1:]]
                        for name, net in nets.items():
                            birth = base.bits[-1] if name.endswith('_passive') else net.branch(slot,*choices)[1]
                            net.change(slot, birth)
                    if g==3:
                        edges = np.asarray(base.edges)
                        dist = distances(edges)
                        for kind in ('local','far'):
                            new, meta = eligible(edges, kind, dist, order)
                            lengths[kind].update(t for item in meta['switches'] for t in item['distances'])
                            for label in (kind,kind+'_passive'):
                                nets[label]=shock(base,new)
                                info[label]=meta
                    for name, net in nets.items():
                        key = f'h{h}_r{root}_g{g}_{name}'
                        row = records[h,root,g,name]
                        assert row['switch_info']==info[name]
                        for field,values in [('edges',net.edges),('tags',net.tags()),
                                             ('births',list(net.bits)),('slots',slots)]:
                            raw = archive[key+'_'+field]
                            assert np.array_equal(raw,values), (key,field)
                            if field in ('edges','tags'):
                                assert hashlib.sha256(raw.tobytes()).hexdigest()==row[field+'_sha256']
                        a = adj(np.asarray(net.edges),len(net.links))
                        assert row['n']==len(net.links) and row['m']==len(net.edges)
                        assert abs(row['f64']-traps(a))<1e-14
                        value, residual, steps = gap(a)
                        error = abs(value/row['gap']-1)
                        assert error < 1e-7
                        errors.append((error,residual,steps))
    return dict(graphs=len(errors), lengths=lengths, max_relative_gap=max(x[0] for x in errors),
                max_residual=max(x[1] for x in errors), max_iterations=max(x[2] for x in errors))


if __name__ == '__main__':
    result = verify()
    print(result)
    (HERE/'verified.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
