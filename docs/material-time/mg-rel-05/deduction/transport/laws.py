"""Finite checks for the passive-bridge and asynchronous resistance laws."""
from collections import defaultdict
import csv
import json
from math import prod
from pathlib import Path
import sys

import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from bridges import cut_volumes
sys.path.insert(0,str(HERE.parents[2]))
from relational_growth_grammar import GADGETS, insert


def grow(edges,i,kind):
    new,_ = insert(edges[i], GADGETS[kind][0], 1+int(np.max(edges)))
    return edges[:i]+edges[i+1:]+new


def direct(edges):
    """Reference method. Delete each edge in turn, then compute components."""
    u,v = np.array(edges).T
    n = 1+max(max(u),max(v))
    degree = np.bincount(np.r_[u,v])
    cuts = []
    for i in range(len(edges)):
        take = np.arange(len(edges))!=i
        graph = coo_matrix((np.ones(take.sum()),(u[take],v[take])),shape=(n,n))
        k, labels = connected_components(graph,directed=False)
        if k==2:
            cuts.append(int(min(np.bincount(labels,weights=degree))))
        else:
            assert k==1
    assert sorted(cuts) == cut_volumes(np.array(edges))
    return len(cuts), sum((u+1)*(2*len(edges)-u+1) for u in cuts)


def check_mass():
    states = [[(0,1)]]
    checked = 0
    for _ in range(3):
        children = []
        for edges in states:
            m = len(edges)
            b,z = direct(edges)
            for tag in 'TD':
                bs,zs = 0,0
                for i in range(m):
                    new = grow(edges,i,tag)
                    children.append(new)
                    bb,zz = direct(new)
                    bs += bb
                    zs += zz
                    checked += 1
                assert bs == (m+1)*b + m*(tag=='T')
                assert zs == (m+11)*z + m*(16*m+32)*(tag=='T')
        states = children
    return checked


def solve(edges):
    """Ground vertex 1, use unit current from vertex 0."""
    n = int(np.max(edges))+1
    incidence = np.zeros((len(edges),n))
    for j,(u,v) in enumerate(edges):
        incidence[j,u],incidence[j,v] = 1,-1
    a = np.delete(incidence,1,axis=1)
    green = np.linalg.inv(a.T@a)
    current = a@green[:,0]
    rho = np.sum((a@green)*a,axis=1)
    assert np.isclose(current@current,green[0,0],atol=1e-10,rtol=0.)
    assert np.abs(current).max() < 1+1e-10
    return green[0,0],current,rho


def check_pure(tag):
    states = [[(0,1)]]
    checked, smallest, error = 0,1.,0.
    for _ in range(4):
        children = []
        for edges in states:
            R,I,rho = solve(edges)
            for i in range(len(edges)):
                new = grow(edges,i,tag)
                children.append(new)
                newR,_,newrho = solve(new)
                smallest = min(smallest,float(min(newrho)))
                delta = (2/3 if tag=='D' else .5)
                guess = delta*I[i]**2/(1-delta*rho[i])
                error = max(error,abs(float(newR-R-guess)))
                if tag=='D':
                    assert min(newrho) >= .7-1e-10
                    assert newR-R >= 1.25*I[i]**2-1e-10
                else:
                    assert abs(newR-R-I[i]**2)<1e-10
                checked += 1
        states = children
    assert error < 1e-10
    return dict(transitions=checked, min_edge_resistance=smallest,max_update_error=error)


def predict(g,m,b,z):
    end = 6**g
    assert end >= m and (end-m)%5==0
    # Products are deterministic. b,z are signed differences.
    b *= prod(1+1/i for i in range(m,end,5))
    z *= prod(1+11/i for i in range(m,end,5))
    return b/end,(z-(2*end+1)*b)/(2*end*end)


def evaluate(d):
    observed = defaultdict(list)
    with (HERE/f'rec0{d}-contrasts.csv').open() as f:
        for r in csv.DictReader(f):
            if r['mode']=='passive':
                observed[int(r['g'])].append([float(r['bridge_fraction']),float(r['unavoidable'])])
    assert all(len(observed[g])==64 for g in (3,4,5))
    m = 6**3
    # Recover exact integers even though the archive stored float differences.
    B,S = np.rint(np.array(observed[3])*[m,2*m*m]).astype(int).T
    assert np.allclose(np.array(observed[3])*[m,2*m*m],np.stack([B,S],axis=1),atol=1e-8,rtol=0)
    Z = S+(2*m+1)*B
    result = dict(mean_delta_B=float(B.mean()),mean_delta_Z=float(Z.mean()),
                  z_sign_counts=[int((np.sign(Z)==v).sum()) for v in (-1,0,1)])
    for g in range(3,8):
        result[g] = dict(predicted=predict(g,m,B.mean(),Z.mean()),
                         observed=np.mean(observed[g],axis=0).tolist() if g<=5 else None)
    return result


if __name__ == '__main__':
    out = dict(ordered_mixed_checks=check_mass(),pure={k:check_pure(k) for k in 'TD'},
               columns=['bridge_fraction_far_minus_local','unavoidable_far_minus_local'],
               passive={f'REC0{d}':evaluate(d) for d in (4,5)})
    (HERE/'laws.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
