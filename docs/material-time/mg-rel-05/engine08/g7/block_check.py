"""Fresh scratch growth and independent generalized block inverse iteration at g7."""
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
import b0_transfer as b


def check(n, edges):
    u,v = edges.T
    adjacency = sparse.coo_matrix((np.ones(len(u)),(u,v)),shape=(n,n)).tocsc()
    adjacency = adjacency + adjacency.T
    d = np.asarray(adjacency.sum(axis=1)).ravel()
    assert d.min() > 0
    lap = sparse.diags(d,format='csc') - adjacency
    inverse = splu(lap + sparse.diags(2e-8*d,format='csc'),permc_spec='MMD_AT_PLUS_A')
    sqrt = np.sqrt(d)[:,None]
    x = np.random.default_rng(8156).standard_normal((n,4))
    for it in range(1,121):
        x -= (d @ x)/d.sum()
        q = np.linalg.qr(sqrt*x,mode='reduced')[0]/sqrt
        lq = lap @ q
        values,rotation = np.linalg.eigh(q.T @ lq)
        vec = q @ rotation[:,0]
        residual = np.linalg.norm((lap @ vec - values[0]*d*vec)/sqrt[:,0])
        if residual < 1e-11:
            break
        x = inverse.solve(d[:,None]*q)
    return dict(n=n,ritz=values.tolist(), residual=float(residual),iterations=it,
                constant_overlap=float(abs(d @ vec)/(d.sum()**.5)))


def run(grammar,root):
    class Captured(Exception):
        pass
    outputs = {}
    original = b.runner.run_task
    wave = json.loads((HERE/'wave1.json').read_text())
    reference = next(r for r in wave['runs'] if r['grammar']==grammar and r['root']==root)
    def capture(task, **kw):
        original(task, **kw)
        for tag in ('base','10'):
            ref = next(x for x in reference['rows'] if x['g']==7 and x['tag']==tag)
            n,edges,source = b.scaling._graph(task,7,tag)
            assert source['graph_sha256']==ref['graph']
            result = check(n, edges)
            result['graph'] = ref['graph']
            result['relative_difference'] = abs(result['ritz'][0]/ref['gap']['gap']-1)
            result['passed'] = bool(result['relative_difference'] < 1e-7 and result['residual'] < 1e-11
                                    and result['constant_overlap'] < 1e-10)
            outputs[tag] = result
        raise Captured
    with tempfile.TemporaryDirectory() as folder, patch.object(b.runner,'run_task',capture):
        try:
            b.trial(Path(folder),grammar,root,'reference',0,7)
        except Captured:
            pass
    assert len(outputs)==2
    return outputs


if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1],int(sys.argv[2])),indent=2,allow_nan=False))
