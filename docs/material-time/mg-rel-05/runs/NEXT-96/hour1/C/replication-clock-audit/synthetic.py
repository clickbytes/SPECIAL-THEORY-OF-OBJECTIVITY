"""Synthetic and stream controls. This stage never opens any clock output."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy import sparse

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1]/'Q/replication-clock'
sys.path.insert(0,str(Q))
import clock
import returns


def exact(s,ids):
    vals,v = np.linalg.eigh(np.eye(len(s))-s)
    weights = np.mean(v[ids]**2,axis=0)
    vals = np.maximum(vals,0.)
    t = (np.arange(20,81)[:,None]*np.arange(2,9,2)/40).reshape(-1,1)
    ticks = t.astype(int)
    walk = ((1-vals/2)**ticks)*(1-(t-ticks)*vals/2)
    return np.array([np.exp(-t*vals)@weights,walk@weights,
                     np.cos(t*np.sqrt(vals))@weights]).reshape(3,61,4)


def check():
    rows = []
    for graph in json.loads((HERE.parent/'C1/fixtures.json').read_text())['fixtures']:
        n = graph['n']
        adjacency = np.zeros((n,n))
        for i,j in graph['edges']:
            adjacency[i,j] = adjacency[j,i] = 1.
        d = adjacency.sum(axis=1)
        s = adjacency/np.sqrt(np.outer(d,d))
        # Deliberately allow shared IDs between the two cohorts.
        for src in (np.stack([np.arange(8),np.arange(n-1,n-9,-1)]),
                    np.tile(np.arange(8),(2,1))):
            a = sparse.csr_matrix(s)
            proposal,err = clock.evaluate(a,src)
            baseline = np.stack([returns.evaluate(a,ids)[0] for ids in src])
            direct = np.stack([exact(s,ids) for ids in src])
            assert proposal.shape==(2,3,61,4)
            single = float(abs(proposal-baseline).max())
            dense = float(abs(proposal-direct).max())
            assert single<1e-12 and dense<1e-12 and err<1e-10
            rows.append(dict(graph=graph['name'],overlap=int(len(np.intersect1d(*src))),
                             dense_error=dense,original_error=single,truncation=err))
    assert clock.NS==0x4e394358 and clock.replicate.NS==0x4e394135
    assert clock.NS not in (0x4e394135,0x4e394136)
    entropy = set()
    for h in range(1,129):
        for c,n in enumerate((37326,174)):
            seed = np.random.SeedSequence([0x4e394358,h,c])
            rnd = np.random.Generator(np.random.PCG64(seed))
            ids = rnd.choice(n,size=8,replace=False)
            np.testing.assert_array_equal(clock.sources(h)[c],ids)
            assert len(set(ids))==8 and min(ids)>=0 and max(ids)<n
            entropy.add(tuple(seed.entropy))
    assert len(entropy)==256 and (0x4e394358,0,9) not in entropy
    return dict(fixtures=rows,entropy_vectors=len(entropy),bootstrap_separate=True)


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
