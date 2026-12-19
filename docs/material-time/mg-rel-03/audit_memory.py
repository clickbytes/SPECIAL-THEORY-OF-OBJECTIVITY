"""Independent snapshot and exact-composition audit of A3 memory grid."""
import hashlib
import json
from pathlib import Path
import numpy as np
from audit_snapshots import read_edges

HERE=Path(__file__).resolve().parent
DATA=HERE/"memory-data"
checks={"snapshot_rows":0,"perturbation_pairs":0,"matched_exact_blocks":0,"matched_size_pairs":0,"trap_rows":0}
for q in (0,25,50,75,90):
    for rep in range(111,117):
        paths=[DATA/f"q{q:03d}-h{rep}-{b}" for b in ("lineage","shuffle")]
        a,b=(np.load(p/"gadget-sequence.npy") for p in paths)
        start=0
        for g in (3,4,5,6):
            end=(6**g-1)//5
            assert a[start:end].sum()==b[start:end].sum()
            checks["matched_exact_blocks"]+=1
            base_counts=[]
            for branch in paths:
                base=branch/f"g{g}-base.json";changed=branch/f"g{g}-10.json"
                x,y=(json.loads(p.read_text()) for p in (base,changed))
                n,ids,d=read_edges(base,x)
                n2,ids2,d2=read_edges(changed,y)
                assert n==n2 and np.array_equal(d,d2)
                net=len(np.setdiff1d(ids,ids2,assume_unique=True))
                assert net==y["perturbation"]["changed"]
                assert abs(net/len(ids)-y["perturbation"]["achieved"])<1e-14
                assert net/len(ids)>=.1
                checks["snapshot_rows"]+=2
                checks["perturbation_pairs"]+=1
                base_counts.append(x["D_count"])
                if g==6:
                    for p,row in ((base,x),(changed,y)):
                        trap=json.loads(p.with_name(p.stem+"-trap.json").read_text())
                        assert trap["F"]["64"]==row["bridges"]["F64"]
                        checks["trap_rows"]+=1
            assert base_counts[0]==base_counts[1]==int(a[:end].sum())
            checks["matched_size_pairs"]+=1
            start=end
        assert start==len(a)==len(b)
out=dict(status="PASS",checks=checks,code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(HERE/"memory-audit.json").write_text(json.dumps(out,indent=2)+"\n")
print(out)
