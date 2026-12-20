"""Reproduce the two historical B0 errors and the two near-pole errors."""
import json
from pathlib import Path
import tempfile
import sys
import subprocess

from admissibility import HERE, OUTPUT, LAB, incidence, rational_inertia, gap_check

# Existing B0 omission script starts a fresh process for the frozen solver.
archive = LAB / "e5-trace-scratch-d839/omission.py"
result = json.loads(subprocess.check_output([sys.executable,str(archive)]))
for row in result:
    expected = row["independent"][1]
    row["frozen_missed_null"] = abs(row["baseline"]["gap"]/expected-1)>1e-7
    row["fast_agrees"] = abs(row["fast"]["gap"]/expected-1)<=1e-7
    assert row["fast_agrees"]
# Exact archived graph generation again, separate from the archived script.
import b0_transfer
import numpy as np
with tempfile.TemporaryDirectory() as tmp:
    data = b0_transfer.trial(Path(tmp),"TD",0,"reference",0,3)
    for row in result:
        original = next(item for item in data["rows"] if item["tag"] == row["tag"])
        assert original["graph"] == row["graph"]
        path, = Path(tmp).rglob("g3-"+row["tag"]+".npz")
        with np.load(path) as f:
            checked = gap_check(int(f["n"]),f["edges"])
        row["grounded_check"]=checked
        assert checked["status"]=="NUMERICALLY_RESOLVED"

# Separately implement full exact inertia with Fraction pivots in admissibility.py,
# using the historical single D graph but no source audit's exact-count function.
audit=LAB/"runs/NEXT-96/hour1/C/reduction-audit"
sys.path.insert(0,str(audit))
from small import Reducer,Q
from pivot import BlockReducer
edges=[(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)]
lap,degree,_,_=incidence(6,edges)
near=[]
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    (root/"v1").mkdir(); (root/"v3").mkdir()
    old=Reducer(Q/"elimination.cpp",root/"v1")
    new=BlockReducer(Q/"elimination.cpp",root/"v3")
    for threshold in (.4226497308103741,1.5773502691896257):
        expect=rational_inertia(lap,degree,threshold)
        observed,pivot=old.count(np.array([0],np.int32),np.array([1],np.uint8),0,np.array([[0,1]]),threshold)
        guarded,gpivot=new.count([0],[1],0,[[0,1]],threshold)
        near.append(dict(threshold=threshold,exact=expect,original=observed,
                         original_scaled_pivot=float(pivot),guarded=guarded,
                         guarded_scaled_pivot=float(gpivot)))
        assert guarded is None
(OUTPUT/"regression.json").write_text(json.dumps(dict(b0=result,near_poles=near),
                                                           indent=2,allow_nan=False)+"\n")
