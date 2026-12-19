"""Independent snapshot invariants, pair accounting, and sequence equality."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

HERE=Path(__file__).resolve().parent


def read_edges(path,row):
    snapshot=path.with_suffix(".npz")
    assert hashlib.sha256(snapshot.read_bytes()).hexdigest()==row["snapshot_sha256"]
    with np.load(snapshot) as data:
        edges=data["edges"].astype(np.int64)
        n=int(data["n"])
    assert np.all(edges>=0) and np.all(edges<n) and np.all(edges[:,0]!=edges[:,1])
    edges=np.sort(edges,axis=1)
    ids=np.sort(edges[:,0]*n+edges[:,1])
    assert len(np.unique(ids))==len(ids)==6**row["generation"]
    assert n==2+4*(len(ids)-1)//5
    ordered=np.column_stack((ids//n,ids%n)).astype("<i8")
    assert hashlib.sha256(ordered.tobytes()).hexdigest()==row["graph_sha256"]
    degree=np.bincount(edges.ravel(),minlength=n)
    assert 0<degree.min()<=degree.max()<=3
    assert np.bincount(degree).tolist()==row["degree_histogram"]
    x,y=edges.T
    adjacency=csr_matrix((np.ones(len(ids)*2),(np.r_[x,y],np.r_[y,x])),shape=(n,n))
    assert connected_components(adjacency,directed=False)[0]==1
    return n,ids,degree


def main():
    folders=[HERE/"data",HERE/"extension-data"]
    totals=Counter()
    for folder in folders:
        for directory in sorted(folder.glob("f*-p*-h*-*")):
            for g in range(3,8):
                base=directory/f"g{g}-base.json";changed=directory/f"g{g}-10.json"
                if not base.exists() or not changed.exists():continue
                a,b=(json.loads(p.read_text()) for p in (base,changed))
                if a["status"]!="COMPUTED" or b["status"]!="COMPUTED":continue
                n,x,d=read_edges(base,a)
                n2,y,d2=read_edges(changed,b)
                assert n==n2 and np.array_equal(d,d2)
                net=len(np.setdiff1d(x,y,assume_unique=True))
                assert net==b["perturbation"]["changed"]
                assert abs(net/len(x)-b["perturbation"]["achieved"])<1e-14
                assert net/len(x)>=.1
                assert net<=int(np.ceil(len(x)*.1))+1
                assert a["D_count"]==b["D_count"]
                totals["snapshot_rows"]+=2
                totals["perturbation_pairs"]+=1
                if directory.name.endswith("-lineage"):
                    shuffle=directory.parent/(directory.name.removesuffix("-lineage")+"-shuffle")
                    control=shuffle/f"g{g}-base.json"
                    if control.exists():
                        c=json.loads(control.read_text())
                        assert a["D_count"]==c["D_count"]
                        totals["matched_composition_size_pairs"]+=1
            if directory.name.endswith("-lineage"):
                control=directory.parent/(directory.name.removesuffix("-lineage")+"-shuffle")
                pa=directory/"gadget-sequence.npy";pb=control/"gadget-sequence.npy"
                if pa.exists() and pb.exists():
                    a=np.load(pa);b=np.load(pb)
                    assert len(a)==len(b)
                    start=0
                    for g in range(3,8):
                        end=(6**g-1)//5
                        if end>len(a):break
                        assert a[start:end].sum()==b[start:end].sum()
                        start=end
                        totals["matched_exact_blocks"]+=1
                    assert start==len(a)
    out={"status":"PASS","checks":dict(totals),"code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/"snapshot-audit.json").write_text(json.dumps(out,indent=2)+"\n")
    print(out)


if __name__=="__main__":
    main()
