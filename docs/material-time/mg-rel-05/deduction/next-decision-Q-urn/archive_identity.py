"""Secondary, symmetric identity-only readout of already published E2 rows."""
import csv
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
FILENAME="e2-identity-complete-pilot-656.json"


def main():
    source=LAB/"e2-e3-readout"/FILENAME
    manifest=LAB/"e2-e3-readout/MECHANISM-656.sha256"
    source_hash=hashlib.sha256(source.read_bytes()).hexdigest()
    lines={name:digest for digest,name in (line.split(maxsplit=1) for line in manifest.read_text().splitlines())}
    assert lines["e2-e3-readout/"+FILENAME]==source_hash
    doc=json.loads(source.read_text())
    groups=defaultdict(dict)
    for group in doc["groups"]:
        c=group["condition"]
        if c["a_pct"]!=c["b_pct"]:
            continue
        key=(c["q_pct"],c["a_pct"],group["generation"])
        groups[key][group["root"]]=group["history_rows"]
    with (HERE/"moments.csv").open() as stream:
        curves={(Fraction(int(r["numerator"]),int(r["denominator"])),int(r["g"])):r
                for r in csv.DictReader(stream)}
    out=[]
    rng=np.random.default_rng(2026122061)
    for (q,e,g),arms in sorted(groups.items()):
        assert set(arms)=={0,1}
        by_arm=[{r["history"]:r for r in arms[root]} for root in (0,1)]
        paired=[]
        unplanned=[]
        for h in doc["expected_history_ids"]:
            a,b=(d[h] for d in by_arm)
            if a["status"]!="COMPUTED" or b["status"]!="COMPUTED":
                unplanned.append(dict(history=h,status=[a["status"],b["status"]]))
                continue
            M=a["expected_edges"]
            assert M==b["expected_edges"]
            counts=[round(r["observed"]*M) for r in (a,b)]
            assert all(abs(r["observed"]-C/M)<1e-12 for r,C in zip((a,b),counts))
            assert sum(counts)==M
            paired.append(dict(history=h,M=M,root0_D=counts[0],root1_D=counts[1]))
        f=Fraction(100-q,100)*Fraction(e,100)
        row=dict(q=q,epsilon=e,g=g,f=str(f),pairs=paired,unplanned=unplanned,
                 computed_pairs=len(paired))
        if paired:
            m=np.array([2*p["root1_D"]/p["M"]-1 for p in paired])
            vec=np.stack((m,m*m,m**4),axis=1)
            draws=vec[rng.integers(len(m),size=(20000,len(m)))].mean(axis=1)
            means=vec.mean(axis=0)
            curve=curves[f,g]
            null=np.array([float(curve[k]) for k in ("m1","m2","m4")])
            if f==0:null=np.ones(3)
            row.update(paired_mean_variance=0.,paired_mean_binder=None,
                       root1_moments=means.tolist(),null_moments=null.tolist(),
                       residual_intervals=(np.quantile(draws,[.025,.975],axis=0)-null).T.tolist())
        out.append(row)
    result=dict(source_sha256=source_hash,paired_counts_checked=sum(r["computed_pairs"] for r in out),groups=out)
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
