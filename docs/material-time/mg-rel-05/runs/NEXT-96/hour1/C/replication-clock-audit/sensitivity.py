"""Descriptive concentration check and independent h107 diagnostics, after scoring."""
from fractions import Fraction
from collections import defaultdict
import csv
import json
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.sparse.linalg import expm_multiply
from graphs import replay
from stats import HERE,Q,load_history,save,NAMES,COHORTS


def exact_walk(edges,src):
    adjacency = defaultdict(list)
    for i,j in edges.tolist():
        adjacency[i].append(j)
        adjacency[j].append(i)
    p = {src:Fraction(1)}
    for _ in range(8):
        out = defaultdict(Fraction)
        for i,mass in p.items():
            out[i] += mass/2
            for j in adjacency[i]:
                out[j] += mass/(2*len(adjacency[i]))
        p = out
    assert sum(p.values())==1
    return p[src]


def other_returns(edges,sources):
    n = 37326
    a,b = edges.T
    adjacency = sparse.csr_matrix((np.ones(len(a)),(a,b)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    p = sparse.diags(1/adjacency.getnnz(axis=1))@adjacency
    lap = sparse.eye(n)-p
    init = np.zeros((n,len(sources)))
    init[sources,np.arange(len(sources))] = 1.
    heat = expm_multiply(-8*lap,init)
    block = sparse.bmat([[None,sparse.eye(n)],[-lap,None]],format='csr')
    wave = expm_multiply(8*block,np.vstack([init,np.zeros_like(init)]))
    return np.stack([heat[sources,np.arange(len(sources))],wave[sources,np.arange(len(sources))]])


def diagnose():
    # Selected after observing the concentration. No change to estimates or sources.
    _,record = load_history(107)
    graphs = replay(107,1,record)
    with np.load(Q/'records/h107.npz',allow_pickle=False) as rec:
        src = rec['sources'][0]
        saved = rec['values'][1,:,0,:,20,3]
    x,y = [set(tuple(sorted(pair)) for pair in g.tolist()) for g in graphs]
    edited = sorted({v for edge in x^y for v in edge})
    a,b = np.array(list(x&y)).T
    common = sparse.csr_matrix((np.ones(len(a)),(a,b)),shape=(37326,37326))
    distance = dijkstra(common+common.T,indices=edited,min_only=True,unweighted=True)[src]
    assert np.isfinite(distance).all()
    walk = [[exact_walk(g,int(v)) for v in src] for g in graphs]
    delta = [i-j for i,j in zip(*walk)]
    for d,change in zip(distance,delta):
        if 2*d>=8:
            assert change==0
    values = np.stack([other_returns(g,src) for g in graphs])
    probes = np.stack([values[:,0,:].mean(axis=1),[float(sum(row)/8) for row in walk],
                       values[:,1,:].mean(axis=1)],axis=1)
    error = float(abs(probes-saved).max())
    assert error<1e-12
    return dict(h=107,root=1,tick=8,sources=src.tolist(),distance=distance.tolist(),
                exact_walk_delta=[str(q) for q in delta],exact_mean=str(sum(delta)/8),
                heat_delta=(values[0,0]-values[1,0]).tolist(),wave_delta=(values[0,1]-values[1,1]).tolist(),
                max_error=error)


def main():
    with (HERE/'signed.csv').open() as f:
        rows = list(csv.DictReader(f))
    out = {}
    for c in COHORTS:
        for p in NAMES:
            errors = np.array([float(v['common_minus_far']) for v in rows
                               if v['process']==p and v['cohort']==c]).reshape(96,2,4)
            assert errors.size==768
            sums = np.sum(errors**2,axis=(1,2))
            out[c+'_'+p] = dict(dominant_history=int(sums.argmax()+33),
                                fraction=float(sums.max()/sums.sum()),
                                histories_above_1e_12=int((abs(errors).max(axis=(1,2))>1e-12).sum()),
                                ticks_above_1e_12=int((abs(errors)>1e-12).sum()))
    result = dict(concentration=out,selected=diagnose())
    save(HERE/'sensitivity.json',(json.dumps(result,indent=2,allow_nan=False)+'\n').encode())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
