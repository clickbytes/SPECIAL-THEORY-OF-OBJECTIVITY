"""D839 synthetic numerical review. No access to campaign rows."""
import sys
import hashlib
import json
from pathlib import Path
import tempfile
import numpy as np
from control import TIMES, tree, torus

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e5_trace_manifest_worker as w
import e5_trace_scratch_validator as validator
from probe_acceleration import shifted_gap


def check_trace(ref, domain):
    n, edges, u, s = ref
    S,d = w._symmetric_normalized_adjacency(n,edges)
    trials = []
    for i in range(3):
        seed = [839, 20261220, domain, i]
        a,b,_,_ = w._trace_curves(S,d,seed)
        payload = dict(n=n,times=TIMES.tolist(),uniform_source=w._summary(a,n,seed+[1]),
                       stationary_weighted=w._summary(b,n,seed+[2]))
        result = validator.validate(payload,u,s)
        for key,est,exact in [('uniform_source',a,u),('stationary_weighted',b,s)]:
            mask = exact>=10/n
            result['metrics'][key]['max_abs_on_exact_mask'] = {
                k:float(np.max(np.abs(est[:k].mean(axis=0)[mask]-exact[mask]))) for k in (32,128)}
        result['seed'] = seed
        trials.append(result)
    return trials


def manifest_negative():
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'test.npz'
        np.savez(f,edges=tree(3)[1])
        task=dict(family=50,history=201,root=0,grammar='TD',q=50,epsilon=25,
                  kernel='candidate',schedule='uniform_edge',initial_graph='single_edge')
        desc=dict(synthetic=True,snapshot_path=str(f),n=7,generation=3,tag='base',task=task)
        m=w.build_synthetic_manifest([desc])
        m['selection_complete']=True
        del m['manifest_sha256']
        m['manifest_sha256']=hashlib.sha256(w._canonical_json(m)).hexdigest()
        try:
            w._verify_manifest(m)
        except ValueError:
            return 'REJECTED'
        return 'ACCEPTED_INVALID_SELECTION'


def gap_review():
    trials=[]
    for n in (10,32,64,128):
        for seed in range(5):
            rng=np.random.default_rng([839,n,seed])
            A=np.triu(rng.random((n,n))<2/n,1)
            A[np.arange(n-1),np.arange(1,n)] = True
            edges=np.argwhere(A)
            A=(A|A.T).astype(float)
            d=A.sum(axis=1)
            expected=np.linalg.eigvalsh(np.eye(n)-A/np.sqrt(np.outer(d,d)))[1]
            result=shifted_gap(n,edges)
            trials.append(dict(n=n,seed=seed,expected=expected,observed=result['gap'],
                               relative_error=abs(result['gap']/expected-1)))
    return trials


if __name__=='__main__':
    np.testing.assert_array_equal(TIMES,w.TIMES)
    for ref in (tree(5),torus(6)):
        independent=validator.exact_irregular_diagonal(ref[0],ref[1])
        np.testing.assert_allclose(ref[2:],independent,rtol=1e-10,atol=1e-12)
    print(json.dumps(dict(environment=w._environment(),manifest_negative=manifest_negative(),
                          gap=gap_review(),torus96=check_trace(torus(96),1),
                          tree12=check_trace(tree(12),2)),indent=2,allow_nan=False))
