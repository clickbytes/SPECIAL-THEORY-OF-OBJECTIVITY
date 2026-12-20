"""Fresh coupled-path experiment. Never reads campaign outputs."""
import copy
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from recovery01 import experiment as rec


def probability(graph, index):
    u,v = graph.edges[index]
    near = (graph.incident[u] | graph.incident[v]) - {index}
    x = graph.tags[index]
    y = sum(graph.tags[i] for i in near)/len(near) if near else x
    return .5*x + .125*(1-x) + .375*y


def volume(graph):
    u,v = np.array(graph.edges).T
    mat = coo_matrix((np.ones(len(u)), (u,v)), shape=(len(graph.incident),)*2).tocsr()
    distances = dijkstra(mat+mat.T, directed=False, unweighted=True, indices=np.arange(174), limit=16)
    return np.stack([(distances <= r).sum(axis=1) for r in rec.RADII], axis=1)


def simulate(h, root):
    with patch.object(rec, 'NS', 0x52564332):
        draws = rec.Draws.make(h)
        ranks = rec.rng(h,7).random(len(draws.slots))
        base = rec.Growth(root)
        base.grow(draws, 3)
        shared = copy.deepcopy(base)
        shared.tags = rec.rng(h,4).permutation(shared.tags).tolist()
    alt = copy.deepcopy(shared)
    passive = copy.deepcopy(shared)
    survivors = list(np.not_equal(base.tags, shared.tags))
    arms = dict(shared=shared, quantile=alt, passive=passive)
    rows = []
    for g in (3,4,5):
        while len(base.edges) < 6**g:
            t = len(base.births)
            slot = int(draws.slots[t])
            p, q = probability(base, slot), probability(alt, slot)
            base.step(draws)
            bit = base.births[t]
            u = p*ranks[t] if bit else p+(1-p)*ranks[t]
            assert int(u < p) == bit
            shared.step(draws)
            # Growth.step consumes replay[t] only.
            alt.step(draws, {t:int(u < q)})
            passive.step(draws, base.births)
            survivors[slot] = survivors[-1]
            survivors.pop()
            survivors.extend([False]*6)
        assert np.array_equal(np.not_equal(passive.tags, base.tags), survivors)
        assert base.edges == passive.edges
        reference = volume(base)
        for name, graph in arms.items():
            distance = np.linalg.norm(volume(graph)-reference)/np.linalg.norm(reference)
            if g == 3 or name == 'passive':
                assert distance == 0
            rows.append(dict(h=h, root=root, g=g, arm=name, D=float(distance),
                             T=float(np.mean(np.not_equal(graph.tags,base.tags))),
                             control_sha256=hashlib.sha256(bytes(base.births)).hexdigest(),
                             births_sha256=hashlib.sha256(bytes(graph.births)).hexdigest()))
    return rows


def analyze(rows):
    index = {(r['h'],r['root'],r['g'],r['arm']):r for r in rows}
    keys = [(h,r,g,a) for h in range(1,33) for r in (0,1) for g in (3,4,5)
            for a in ('quantile','shared','passive')]
    if len(rows) != len(keys) or set(index) != set(keys):
        raise ValueError('incomplete or duplicated cells')
    def observations(a, g):
        return np.array([[[index[h,r,g,a][metric] for metric in ('T','D')]
                          for r in (0,1)] for h in range(1,33)])
    delta = observations('quantile',5) - observations('shared',5)
    x = delta.mean(axis=1)
    estimate = x.mean(axis=0)
    draws = np.random.default_rng(202612202).integers(32,size=(20000,32))
    ci = np.quantile(x[draws].mean(axis=1), [.0125,.9875],axis=0)
    rng = np.random.default_rng(202612203)
    count = np.zeros(2,dtype=int)
    for _ in range(100):
        signs = 2*rng.integers(2,size=(1000,32))-1
        count += (np.abs((signs[:,:,None]*x).mean(axis=1)) >= abs(estimate)).sum(axis=0)
    p = (1+count)/100001
    order = np.argsort(p)
    adj = np.empty(2)
    adj[order] = np.minimum(1,np.maximum.accumulate(p[order]*[2,1]))
    return dict(columns=['T','D'], paired_history_delta=x.tolist(), mean=estimate.tolist(),
                by_root=delta.mean(axis=0).tolist(), intervals=ci.T.tolist(), p=p.tolist(),
                holm=adj.tolist(), sensitive=bool(ci[1,0]<0 and adj[0]<=.05),
                means={arm:[observations(arm,g).mean(axis=(0,1)).tolist() for g in (3,4,5)]
                       for arm in ('shared','quantile','passive')})


if __name__ == '__main__':
    rows = [r for h in range(1,33) for root in (0,1) for r in simulate(h,root)]
    for name,data in [('observations',rows),('analysis',analyze(rows))]:
        tmp = HERE/(name+'.tmp')
        tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
        tmp.replace(HERE/(name+'.json'))
