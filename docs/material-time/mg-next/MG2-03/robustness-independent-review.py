"""Independent snapshot audit of MG2-03 basic perturbation records."""
import hashlib
import itertools
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

HERE=Path(__file__).parent
HISTORIES=range(51,59)
VARIANTS=["C0","C1","C2","C3","C4"]
THRESHOLDS=["0.0","0.02","0.1","0.25"]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def graph_info(path,n,expected_hash):
    with np.load(path,allow_pickle=False) as data:
        edges=data["edges"].astype(np.int64)
    assert edges.ndim==2 and edges.shape[1]==2
    assert edges.min()>=0 and edges.max()<n
    a,b=edges.T
    encoded=np.sort(np.minimum(a,b)*n+np.maximum(a,b))
    degrees=np.bincount(edges.ravel(),minlength=n)
    A=csr_matrix((np.ones(2*len(edges),dtype=np.int8),(np.r_[a,b],np.r_[b,a])),shape=(n,n))
    info=dict(hash_match=digest(path)==expected_hash,edge_count=int(len(edges)),unique=bool(np.all(np.diff(encoded)>0)),
              loop_free=bool(np.all(a!=b)),component_count=int(connected_components(A,directed=False,return_labels=False)),
              max_degree=int(degrees.max()))
    return info,encoded,degrees

def main():
    start=time.monotonic()
    report=[]
    for history,variant in itertools.product(HISTORIES,VARIANTS):
        row_path=HERE/"data"/"b0.5-l1"/str(history)/variant/"37326.json"
        row=json.loads(row_path.read_text())
        n=row["n"]
        original,edges,degree=graph_info(HERE/row["snapshot"],n,row["sha256"])
        m=len(edges)
        assert original["hash_match"] and original["unique"] and original["loop_free"] and original["component_count"]==1
        for policy,threshold in itertools.product(["False","True"],THRESHOLDS):
            branch=row["robustness"][policy][threshold]
            path=HERE/branch.get("snapshot",row["snapshot"])
            current,new_edges,new_degree=graph_info(path,n,branch["snapshot_sha256"])
            changed=int(np.setdiff1d(edges,new_edges,assume_unique=True).size)
            target=float(threshold)
            recorded=branch["perturbation"]
            reached=changed/m>=target
            excess=changed-int(np.ceil(target*m))
            checks=dict(original_hash=original["hash_match"],snapshot_hash=current["hash_match"],
                        original_simple=original["unique"] and original["loop_free"],snapshot_simple=current["unique"] and current["loop_free"],
                        connected=current["component_count"]==1 and original["component_count"]==1,same_edge_count=current["edge_count"]==m,
                        same_per_node_degrees=bool(np.array_equal(degree,new_degree)),degree_bound=current["max_degree"]<=3,
                        reported_changed=changed==recorded["changed"],actual_fraction=abs(changed/m-recorded["achieved"])<1e-14,
                        target=recorded["target"]==target,reached=reached and recorded["reached"],overshoot=0<=excess<=2,
                        attempt_accounting=recorded["attempts"]==recorded["accepted"]+recorded["invalid"]+recorded["rejected_energy"],
                        energy_independent_no_rejections=policy=="True" or recorded["rejected_energy"]==0)
            report.append(dict(history=history,variant=variant,policy=policy,threshold=target,n=n,edges=m,changed=changed,
                               actual_fraction=changed/m,overshoot_edges=excess,original_snapshot=row["snapshot"],
                               original_sha256=row["sha256"],snapshot=str(path.relative_to(HERE)),snapshot_sha256=branch["snapshot_sha256"],
                               checks=checks,passed=all(checks.values())))
    data=dict(cells=report,expected=320,passed=sum(r["passed"] for r in report),wall_seconds=time.monotonic()-start,
              max_overshoot_edges=max(r["overshoot_edges"] for r in report),script_sha256=digest(Path(__file__)),
              command="OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python robustness-independent-review.py")
    (HERE/"robustness-independent-review-results.json").write_text(json.dumps(data,indent=2)+"\n")
    print(data["passed"],data["expected"],data["wall_seconds"],data["max_overshoot_edges"])
if __name__=="__main__":
    main()
