"""ARC-C3 independent degree-weighted inverse iteration and index resampling."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from measure import check,HERE,BASE,reconstruct
from solver import spectrum


def inverse(edges):
    # Generalized Laplacian Rayleigh–Ritz iteration with constant deflation.
    n = 1+int(edges.max())
    a,b = edges.T
    adjacency = sparse.csr_matrix((np.ones(len(a)),(a,b)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    degree = adjacency.getnnz(axis=1).astype(float)
    root = np.sqrt(degree)[:,None]
    lap = sparse.diags(degree)-adjacency
    factor = splu((lap+1e-8*sparse.diags(degree)).tocsc(),permc_spec='MMD_AT_PLUS_A')
    x = np.cos((np.arange(n)[:,None]+.37)*np.sqrt(np.arange(1,25))[None,:])
    for step in range(1,101):
        x -= (degree@x)/degree.sum()
        v = np.linalg.qr(x*root,mode='reduced')[0]/root
        values,rotation = np.linalg.eigh(v.T@(lap@v))
        z = v@rotation[:,:9]
        errors = np.linalg.norm((lap@z-degree[:,None]*z*values[:9])/root,axis=0)
        if max(errors/values[:9])<1e-7:
            return values[:9],z*root,step,float(max(errors/values[:9]))
        x = factor.solve(degree[:,None]*v)
    raise RuntimeError('Block inverse iteration failed to converge')


def audit_probes(row):
    checks = []
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for r,(graphs,_) in enumerate(reconstruct(1,archive)):
            bases = []
            for name,g in zip(('local','far'),graphs):
                saved = row['roots'][r][name]
                values,v,n,err = inverse(g)
                independent = float(max(abs(values/saved['values']-1)))
                assert independent<1e-7
                direct,_ = spectrum(g,37326)
                disagreement = {}
                for k,quality in saved['overlap'].items():
                    if quality is None:
                        continue
                    m = int(k)
                    cosines = np.linalg.svd(v[:,:m].T@direct[:,:m],compute_uv=False)
                    disagreement[k] = float(max(abs(1-cosines**2)))
                    assert disagreement[k]<1e-6
                bases.append(v)
                checks.append(dict(root=r,arm=name,residual=err,iterations=n,
                                   relative_error=independent,max_squared_sine=disagreement))
            x,y = bases
            for k,expected in row['roots'][r]['spans'].items():
                if expected is not None:
                    m = int(k)
                    angles = np.linalg.svd(x[:,:m].T@y[:,:m],compute_uv=False)
                    assert abs(np.mean(angles**2)-expected)<1e-6
    return checks


def audit_bootstrap(rows):
    samples = np.random.Generator(np.random.PCG64([0x4e394346,0,8])).choice(32,(20000,32))
    ids = np.vstack((np.arange(32),samples))
    def averaged(x):
        return np.asarray(x)[ids].mean(axis=(1,2))
    raw = np.array([[[np.log(s[arm]['values'][:8]) for arm in ('local','far')]
                     for s in row['roots']] for row in rows])
    log = raw[:,:,1]-raw[:,:,0]
    estimates = {}
    for j in range(8):
        estimates[f'heat_{j+1}'] = np.exp(averaged(log[:,:,j]))
        estimates[f'wave_{j+1}'] = np.exp(averaged(log[:,:,j]/2))
        if j:
            estimates[f'relative_{j+1}'] = np.exp(averaged(log[:,:,j]-log[:,:,0]))
    for k in ('1','2','4','8'):
        spans = np.array([[s['spans'][k] for s in row['roots']] for row in rows],dtype=float)
        if np.all(np.isfinite(spans)):
            estimates[f'overlap_{k}'] = averaged(spans)
    ref = json.loads((HERE/'summary.json').read_text())['results']
    assert set(ref)==set(estimates)
    worst = 0.
    for name,x in estimates.items():
        row = ref[name]
        old = [row['estimate'],*row['marginal95'],*row['simultaneous']]
        new = [x[0],*np.percentile(x[1:],[2.5,97.5,2.5/27,100-2.5/27])]
        worst = max(worst,float(np.max(abs(np.subtract(old,new)))))
    assert worst<1e-12
    return dict(quantities=len(ref),max_error=worst)


def main():
    check()
    rows = [json.loads((HERE/f'records/h{h:02d}.json').read_text())['data'] for h in range(1,33)]
    print(json.dumps(dict(bootstrap=audit_bootstrap(rows),probes=audit_probes(rows[0])),indent=2))


if __name__=='__main__':
    main()
