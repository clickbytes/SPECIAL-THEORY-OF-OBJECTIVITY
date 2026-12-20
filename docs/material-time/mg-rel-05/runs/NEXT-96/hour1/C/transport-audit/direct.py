"""Full-graph check of Q's g3 and g4 reduction on all original vertex pairs."""
import csv
import hashlib
import json
import os
from pathlib import Path
import resource
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[4]/'recovery05'
SOURCE = HERE.parents[1]/'Q/ancestral-transport'
N = 174


def full(edges,n):
    # Incidence Laplacian, grounded at original vertex 173.
    ids = np.tile(np.arange(len(edges)),2)
    endpoints = edges.T.ravel()
    incidence = sparse.csc_matrix((np.repeat([1.,-1.],len(edges)),(endpoints,ids)),
                                  shape=(n,len(edges)))
    lap = incidence@incidence.T
    adjacency = sparse.diags(lap.diagonal())-lap
    distances = shortest_path(adjacency,method='D',indices=np.arange(N),unweighted=True)[:,:N]
    assert np.isfinite(distances).all() and np.array_equal(distances,distances.T)
    keep = np.arange(n)!=N-1
    grounded = lap[keep,:][:,keep].tocsc()
    rhs = np.zeros((n-1,N-1))
    np.fill_diagonal(rhs,1)
    x = splu(grounded).solve(rhs)
    err = float(abs(grounded@x-rhs).max())
    assert err<1e-10
    inverse = np.zeros((N,N))
    inverse[:-1,:-1] = x[:N-1,:]
    d = inverse.diagonal()
    resistance = d[:,None]+d[None,:]-inverse-inverse.T
    i,j = np.triu_indices(N,1)
    assert np.all(resistance[i,j]>0)
    return dict(old_mean_resistance=resistance[i,j].mean(),old_mean_distance=distances[i,j].mean(),
                terminal_resistance=resistance[0,1],terminal_distance=distances[0,1],
                mean_commute=2*len(edges)*resistance[i,j].mean()),err


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    with (SOURCE/'levels.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if int(r['g'])<=4]
    assert len({(r['history'],r['root'],r['arm'],r['g']) for r in rows})==len(rows)==256
    observations = json.loads((BASE/'observations.json').read_text())
    hashes = {(r['history'],r['root'],r['arm'],r['g']):r['edges_sha256'] for r in observations}
    worst = {}
    residual = 0.
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for record in rows:
            h,r,g = (int(record[k]) for k in ('history','root','g'))
            arm = record['arm']
            edges = archive[f'h{h}_r{r}_g{g}_{arm}_edges']
            assert hashlib.sha256(edges.tobytes()).hexdigest()==hashes[h,r,arm,g]
            results,err = full(edges,int(edges.max())+1)
            residual = max(err,residual)
            for name,value in results.items():
                reference = float(record[name])
                if name.endswith('distance'):
                    assert value==reference
                rel = abs(value/reference-1)
                assert rel<1e-8
                worst[name] = max(worst.get(name,0.),float(rel))
    print(json.dumps(dict(graphs=len(rows),pairs_per_graph=N*(N-1)//2,peak_absolute_residual=residual,
                          max_relative_differences=worst),indent=2))


if __name__=='__main__':
    main()
