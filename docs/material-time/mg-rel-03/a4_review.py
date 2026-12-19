"""Independently recompute A4 stored spectral masks, plateaux and mode-rank checks.

This verifies recorded diagnostics and provenance; it does not rerun eigensolvers.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json

import numpy as np
import run
import depth_extension as depth

HERE=run.HERE


def path_for(task):
    rep,g,branch,tag,kind=task
    p=0 if branch=="iid" else 75
    return depth.DATA/run.label(5,p,rep,branch)/f"g{g}-{tag}-{kind}.json"


def raw_hash(path):
    with np.load(path) as data:
        n=int(data["n"])
        edges=np.sort(data["edges"].astype(np.int64),axis=1)
    ids=np.sort(edges[:,0]*n+edges[:,1])
    assert len(np.unique(ids))==len(ids)
    assert len(ids)==(5*n-6)//4
    ordered=np.column_stack((ids//n,ids%n)).astype("<i8")
    digest=hashlib.sha256(ordered.tobytes()).hexdigest()
    degrees=np.bincount(edges.ravel(),minlength=n)
    return digest,n,degrees


def check_spectrum(record,n):
    result=record["spectrum"]; assert result["method"]=="SLQ"
    continuation=result.get("numeric_continuation")
    if continuation is not None:
        assert continuation["method"]=="exact_prefix FP64 recurrence, nested prefix reuse"
        assert continuation["source_sha256"]==run.hash_file(HERE/"optimization/exact_prefix.py")
        assert continuation["driver_sha256"]==run.hash_file(HERE/"optimization/fast_spectrum.py")
    stages=result["stages"]; assert len(stages) in (1,2)
    for i,stage in enumerate(stages):
        assert tuple(stage["orders"])==((256,512),(512,1024))[i]
        hi,lo,l,r=({k:np.asarray(v) for k,v in stage[name].items()} for name in ("higher","lower","first","second"))
        P,ds,s=hi["P"],hi["ds"],hi["slope"]
        nominal=(P>=10/n)&(ds>=.8)&(np.abs(s)<=.15)
        robust=(P-2*hi["P_se"]>=10/n)&(ds-2*hi["ds_se"]>=.8)&(np.abs(s)+2*hi["slope_se"]<=.15)
        nested=(np.abs(P-lo["P"])<=.02*P)&(np.abs(ds-lo["ds"])<=.05)&(np.abs(s-lo["slope"])<=.05)
        split=np.ones(P.shape,dtype=bool)
        for key,floor in (("P",.02*P),("ds",.05),("slope",.05)):
            limit=np.maximum(3*np.hypot(l[key+"_se"],r[key+"_se"]),floor)
            split &= np.abs(l[key]-r[key])<=limit
        masks={"nominal":nominal,"robust":robust,"nested":nested,"split":split}
        for key,mask in masks.items():
            assert np.array_equal(mask,stage[key]),key
        if i==0:
            assert len(stages)==(2 if np.any(robust&split&~nested) else 1)
        ix=np.flatnonzero(robust&nested&split)
        spans=np.split(ix,np.where(np.diff(ix)>1)[0]+1) if len(ix) else []
        best=max(spans,key=len) if spans else []
        expected=stage["plateau"]
        if len(best):
            assert expected["points"]==len(best)
            assert expected["octaves"]==(best[-1]-best[0])/8
            assert np.isclose(expected["median"],np.median(ds[best]),atol=1e-13,rtol=0.)
            assert expected["start"]==run.core.gs.T[best[0]] and expected["end"]==run.core.gs.T[best[-1]]
        else:
            assert expected["points"]==0 and expected["octaves"]==0
    assert result["plateau"]==stages[-1]["plateau"]
    return len(stages)


def check_modes(record):
    modes=record["modes"]
    if "starts" not in modes:
        return 0
    starts=modes["starts"]
    assert len(starts)==2
    verified=0
    for rank in (8,16):
        info=modes[str(rank)]
        if info["status"]!="COMPUTED":continue
        inferred=[]
        for start in starts:
            vals=np.array(start["eigenvalues"])
            residual=np.array(start["residuals"])
            assert len(vals)==len(residual)==40 and np.all(np.diff(vals)>=0)
            assert residual.max()<=1e-8
            tol=max(1e-12,1e-5*vals[rank],10*residual.max())
            inferred.append(int(np.count_nonzero(vals<=vals[rank]+tol)-1))
        assert inferred[0]==inferred[1]==info["rank"] and rank<=info["rank"]<39
        assert 1-1e-5<=info["overlap"]<=1+1e-10
        assert 0<info["PR"]<=1+1e-10
        assert all(0<=x<=1+1e-10 for x in info["trap_share"].values())
        verified+=1
    return verified


def main():
    depth.extend.configure()
    counts=Counter()
    rows=[]
    cache={}
    for task in depth.task_order():
        rep,g,branch,tag,kind=task
        path=path_for(task)
        if not path.exists():
            counts["absent"]+=1
            rows.append(dict(task=task,status="ABSENT"))
            continue
        record=json.loads(path.read_text())
        if record["status"]!="COMPUTED":
            counts["blocked"]+=1;rows.append(dict(task=task,status=record["status"]));continue
        src=path.parent/f"g{g}-{tag if tag!='random' else 'base'}.npz"
        if src not in cache:cache[src]=raw_hash(src)
        digest,n,degrees=cache[src]
        assert digest==record["source_graph_sha256"]
        if tag=="random":
            random=path.with_suffix(".npz")
            assert hashlib.sha256(random.read_bytes()).hexdigest()==record["snapshot_sha256"]
            actual,n2,d2=raw_hash(random)
            assert n==n2 and np.array_equal(degrees,d2)
            assert record["control"]["trials"]<=256
        else:actual=digest
        assert actual==record["graph_sha256"]
        counts["recorded_graph_checks"]+=1
        if kind=="spectrum":
            counts["spectra"]+=1
            if "numeric_continuation" in record["spectrum"]:counts["exact_prefix_spectra"]+=1
            counts["nested_stages"]+=check_spectrum(record,n)
        else:
            counts["mode_records"]+=1
            verified=check_modes(record)
            counts["verified_projector_ranks"]+=verified
            if verified!=2:counts["unverified_mode_records"]+=1
        rows.append(dict(task=task,status="CHECKED"))
    result=dict(counts=dict(counts),rows=rows,code_sha256=run.hash_file(Path(__file__)))
    run.atomic_json(HERE/"a4-review-results.json",result)
    print(result["counts"])


if __name__=="__main__":
    main()
