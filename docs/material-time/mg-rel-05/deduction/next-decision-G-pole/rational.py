"""Retrospective two worst-case exact rational threshold counts."""
import csv
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import cases,digest,switched,Growth,draws_for
sys.path.insert(0,str(HERE.parent/"transport"))
from certificate import inertia

WORST=(121,70)


def worker(h):
    index_row=next(r for r in csv.DictReader((HERE.parent/"next-decision-G-modes/arms.csv").open())
                   if r["cohort"]=="A4r2" and int(r["history"])==h and int(r["root"])==0 and r["arm"]=="far")
    cohort,h,root,ns,edits,index,_=next(r for r in cases() if r[:3]==("A4r2",h,0))
    draws=draws_for(ns,h)
    control=Growth(root);control.grow(draws,3)
    base=np.asarray(control.edges,dtype="<i4")
    control.grow(draws,5)
    net=Growth(root);net.grow(draws,3)
    net.edges=[tuple(e) for e in switched(base,edits["far"]).tolist()]
    net.reindex(len(net.incident))
    net.grow(draws,5,control.births)
    raw=np.asarray(net.edges,dtype="<i4")
    assert digest(raw.tobytes())==index[root,5,"far"]["edges_sha256"]
    exact=float(index_row["gap5"])
    quadratic=float(index_row["quadratic5"])
    denominator=10**9
    numerator=int((exact+quadratic)*denominator/2)
    assert exact<numerator/denominator<quadratic
    result=inertia(raw,numerator,denominator)
    assert result["below"]>=2
    return dict(history=h,root=0,arm="far",status="EXACT_RATIONAL_INERTIA",threshold=[numerator,denominator],
                measured=exact,quadratic=quadratic,edges_sha256=digest(raw.tobytes()),**result)


def main():
    out=[]
    for h in WORST:
        try:
            process=subprocess.run([sys.executable,str(Path(__file__).resolve()),str(h)],
                                   capture_output=True,text=True,timeout=90,check=True)
            out.append(json.loads(process.stdout))
        except subprocess.TimeoutExpired:
            out.append(dict(history=h,root=0,arm="far",status="TIMEOUT_90S"))
        except subprocess.CalledProcessError as e:
            out.append(dict(history=h,root=0,arm="far",status="WITHHELD",error=e.stderr))
    (HERE/"rational.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    if len(sys.argv)>1:
        print(json.dumps(worker(int(sys.argv[1]))))
    else:
        main()
