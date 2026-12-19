"""Exact graph-only coherent size screen with an equitable refinement canonicalizer."""
import argparse
from collections import Counter, deque
from functools import lru_cache
import json
import math
from pathlib import Path
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.special import logsumexp

from coherent_selection import graph_info, ground, moves, relabel_graph
from relational_exact import metrics


CATALOGUE = {8: 5, 10: 19, 12: 85, 14: 509}
B_VALUES = (0, .25, 1, 4)


def refine(graph, partition):
    """Split each ordered cell by its neighbor-count vector, preserving equivariance."""
    while True:
        masks = [sum(1 << v for v in cell) for cell in partition]
        updated = []
        for cell in partition:
            groups = {}
            for v in cell:
                signature = tuple((graph[v] & mask).bit_count() for mask in masks)
                groups.setdefault(signature, []).append(v)
            updated.extend(tuple(groups[key]) for key in sorted(groups))
        updated = tuple(updated)
        if updated == partition:
            return updated
        partition = updated


@lru_cache(maxsize=100000)
def canonicalize(graph):
    """Return canonical adjacency and exact automorphism order by full IR traversal."""
    n = len(graph)
    best = None
    count = 0

    def visit(partition):
        nonlocal best, count
        partition = refine(graph, partition)
        for i, cell in enumerate(partition):
            if len(cell) > 1:
                for v in cell:
                    remaining = tuple(w for w in cell if w != v)
                    visit(partition[:i] + ((v,), remaining) + partition[i+1:])
                return
        permutation = [0] * n
        for label, (old,) in enumerate(partition):
            permutation[old] = label
        image = relabel_graph(graph, permutation)
        if best is None or image < best:
            best, count = image, 1
        elif image == best:
            count += 1

    visit((tuple(range(n)),))
    assert count > 0 and math.factorial(n) % count == 0
    return best, count


def validate_graph(graph):
    assert all(mask.bit_count() == 3 and not mask & (1 << v)
               for v, mask in enumerate(graph))
    assert all(bool(graph[i] & (1 << j)) == bool(graph[j] & (1 << i))
               for i in range(len(graph)) for j in range(i))
    assert metrics(graph, 3) is not None


def explore(n, deadline):
    initial = tuple((1 << ((v-1) % n)) | (1 << ((v+1) % n)) | (1 << ((v+n//2) % n))
                    for v in range(n))
    root, auto = canonicalize(initial)
    pending = deque([root])
    automorphisms = {root: auto}
    transitions = {}
    while pending:
        if time.monotonic() > deadline:
            raise TimeoutError(f'n={n} BFS reached {len(automorphisms)} classes')
        graph = pending.popleft()
        validate_graph(graph)
        hits = Counter()
        for changed, weight in moves(graph).items():
            validate_graph(changed)
            canonical, auto = canonicalize(changed)
            if canonical not in automorphisms:
                automorphisms[canonical] = auto
                pending.append(canonical)
            else:
                assert auto == automorphisms[canonical]
            hits[canonical] += weight
        transitions[graph] = hits
        # Relabel by modular affine permutation with reversal/rotation.
        permutation = [(n-1-i+3) % n for i in range(n)]
        relabeled = relabel_graph(graph, permutation)
        assert canonicalize(relabeled) == (graph, automorphisms[graph])
        assert sum(moves(relabeled).values()) == sum(hits.values())
    assert len(automorphisms) == len(transitions) == CATALOGUE[n]
    graphs = sorted(automorphisms)
    index = {g:i for i,g in enumerate(graphs)}
    mult_int = [math.factorial(n)//automorphisms[g] for g in graphs]
    rows, cols, weights = [], [], []
    for i, g in enumerate(graphs):
        for h, w in transitions[g].items():
            j = index[h]
            assert mult_int[i]*w == mult_int[j]*transitions[h][g]
            rows.append(i); cols.append(j); weights.append(w)
    raw = coo_matrix((weights,(rows,cols)), shape=(len(graphs),len(graphs))).tocsr()
    mult = np.array(mult_int, dtype=float)
    A = diags(np.sqrt(mult)) @ raw @ diags(1/np.sqrt(mult))
    D = np.asarray(raw.sum(axis=1)).ravel()
    info = []
    for g, multiplicity in zip(graphs,mult_int):
        if time.monotonic() > deadline:
            raise TimeoutError(f'n={n} metrics after {len(info)} classes')
        info.append(dict(graph_info(g,multiplicity), automorphism_order=automorphisms[g]))
    return raw, A.tocsr(), D, mult, info


def entropy(p, mult):
    positive = p > 0
    h = -float(p[positive] @ np.log(p[positive]))
    h_label = h + float(p @ np.log(mult))
    return h, h_label, float(np.log(mult.sum())-h_label)


def calculate(n, deadline):
    canonicalize.cache_clear()
    raw,A,D,mult,info = explore(n, deadline)
    F = np.array([g['F'] for g in info])
    d = np.array([g['distance'] for g in info])
    c = np.array([g['conductance'] for g in info])
    diameter = np.array([g['diameter'] for g in info])
    init = np.sqrt(mult/mult.sum())
    coo = A.tocoo()
    weights = coo.data*np.sqrt(mult[coo.col]/mult[coo.row])
    records=[]
    for b in B_VALUES:
        if time.monotonic() > deadline:
            raise TimeoutError(f'n={n} spectra after b rows {len(records)}')
        V=b*F
        pi=np.exp(np.log(mult)+V-logsumexp(np.log(mult)+V))
        diff=V[coo.col]-V[coo.row]
        diag=np.bincount(coo.row,weights=weights*np.exp(np.minimum(0,diff)),minlength=len(V))
        rk=diags(diag)-coo_matrix((coo.data*np.exp(-abs(diff)/2),(coo.row,coo.col)),shape=A.shape).tocsr()
        hamiltonians={'RK':rk,'L':diags(D-V)-A,'A':-A-diags(V)}

        def summarize(p):
            order=np.argsort(-p,kind='stable')
            margin=float(p[order[0]]-p[order[1]])
            h,hl,deficit=entropy(p,mult)
            return dict(graph_probability=p.tolist(),top_class=int(order[0]),margin=margin,
                        mean_distance=float(p@d),mean_diameter=float(p@diameter),
                        mean_conductance=float(p@c),mean_F=float(p@F),mean_move_degree=float(p@D),
                        mass_max_distance=float(p[d==max(d)].sum()),
                        mass_min_conductance=float(p[c==min(c)].sum()),
                        class_entropy=h,label_entropy=hl,label_entropy_deficit=deficit,
                        TV_classical=float(abs(p-pi).sum()/2))
        classical=summarize(pi)
        row=dict(b=b,K=0,classical=classical,models={})
        for name,H in hamiltonians.items():
            p,checks=ground(H,init)
            if name=='RK':
                checks['probability_error']=float(max(abs(p-pi)))
                assert checks['probability_error'] <= 1e-8
            if name=='L' and b==0:
                assert max(abs(p-mult/mult.sum())) <= 1e-8
            result={**checks,**summarize(p)}
            result['selection_change']=(result['top_class']!=classical['top_class'] and
                                        min(result['margin'],classical['margin'])>1e-6)
            row['models'][name]=result
        records.append(row)
    return dict(n=n,joint=False,graph_classes=info,basis_states=int(sum(g['labeled_count'] for g in info)),
                quotient_states=len(info),records=records)


def crosscheck(row, parent):
    reference=next(x for x in parent['rows'] if x['n']==8 and not x['joint'])
    target={tuple(g['graph']):i for i,g in enumerate(row['graph_classes'])}
    mapping=[]
    for ref in reference['graph_classes']:
        key,auto=canonicalize(tuple(ref['graph']))
        i=target[key]; mapping.append(i)
        got=row['graph_classes'][i]
        for field in ('labeled_count','move_degree','diameter','distance','conductance','F'):
            assert got[field]==ref[field], (field,got[field],ref[field])
        assert got['automorphism_order']==auto
    assert row['basis_states']==reference['basis_states']
    maxerr=0
    for a,b in zip(row['records'],reference['records']):
        assert a['b']==b['b']
        for key in ('classical','RK','L','A'):
            p=a['classical'] if key=='classical' else a['models'][key]
            old=b['classical'] if key=='classical' else b['models'][key]
            maxerr=max(maxerr,max(abs(np.array(p['graph_probability'])[mapping]-old['graph_probability'])))
    assert maxerr<=1e-8
    return dict(graph_classes=len(mapping),max_probability_error=float(maxerr),counts_and_metrics_exact=True)


def run(max_n,budget):
    start=time.monotonic(); deadline=start+budget
    parent=json.loads(Path(__file__).with_name('coherent-selection-results.json').read_text())
    rows=[]; stopped=None
    for n in CATALOGUE:
        if n>max_n:
            break
        t=time.monotonic()
        try:
            row=calculate(n,deadline)
            if n==8:
                row['labelled_crosscheck']=crosscheck(row,parent)
        except TimeoutError as e:
            stopped=str(e)
            break
        print(f'n={n} classes={row["quotient_states"]} labelled={row["basis_states"]} seconds={time.monotonic()-t:.3f}',file=sys.stderr,flush=True)
        rows.append(row)
    return dict(schema=1,rows=rows,stopped=stopped)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-n',type=int,choices=CATALOGUE,default=14)
    parser.add_argument('--budget',type=float,default=600)
    args=parser.parse_args()
    print(json.dumps(run(args.max_n,args.budget),sort_keys=True,separators=(',',':'),allow_nan=False))
