"""Numerical candidate fallback and independent exact bracket certification."""
from pathlib import Path
import argparse
import json
import resource
import subprocess
import sys
import time

import numpy as np
from scipy.sparse.linalg import eigsh

from fixture import HERE,safe_root,write_json
from full_probe import verify_fixture
from native import sha,digest
from bigbench import enforce_resources,headroom
from verified_relaxation import verified_gap
from gap_index import incidence,sparse_count,ORDERINGS,WIDTHS
import certificate
import certificate_extension


def fast_candidate(n,edges):
    begin=time.perf_counter()
    runs=[];brackets=[]
    try:
        lap,degree,operator,null=incidence(n,edges)
        for shift,seed in ((-1e-9,0x4e3301),(-1e-7,0x4e3302)):
            values,vectors=eigsh(operator,k=2,sigma=shift,which="LM",tol=1e-10,maxiter=500,
                                  ncv=min(n,24),v0=np.random.default_rng(seed).standard_normal(n))
            order=np.argsort(values);values=values[order];vectors=vectors[:,order]
            gap=float(values[1])
            residuals=[float(np.linalg.norm(operator@vectors[:,i]-values[i]*vectors[:,i])) for i in (0,1)]
            null_overlap=abs(1-abs(float(null@vectors[:,0])))
            positive_overlap=abs(float(null@vectors[:,1]))
            valid=(np.isfinite(values).all() and gap>1e-12 and
                   abs(values[0])<min(1e-12,1e-4*gap) and
                   max(residuals)<min(1e-10,1e-4*gap) and null_overlap<=1e-10 and positive_overlap<=1e-10)
            runs.append(dict(shift=shift,seed=seed,values=values.tolist(),residuals=residuals,
                             null_alignment_error=null_overlap,positive_null_overlap=positive_overlap,valid=bool(valid)))
        gap=runs[0]["values"][1]
        agreement=abs(runs[1]["values"][1]/gap-1) if gap>0 else None
        if not all(row["valid"] for row in runs) or agreement is None or agreement>1e-7:
            return dict(status="WITHHELD_SCALAR",runs=runs,relative_agreement=agreement,
                        seconds=time.perf_counter()-begin)
        for width in WIDTHS:
            lower=gap*(1-width);upper=gap*(1+width)
            left=[sparse_count(lap,degree,lower,ordering) for ordering in ORDERINGS]
            right=[sparse_count(lap,degree,upper,ordering) for ordering in ORDERINGS]
            ok=(all(row["status"]=="RESOLVED" and row["count"]==1 for row in left)
                and all(row["status"]=="RESOLVED" and row["count"]>=2 for row in right)
                and len({row["count"] for row in right})==1)
            brackets.append(dict(relative_halfwidth=width,lower=lower,upper=upper,
                                 lower_counts=left,upper_counts=right,success=ok))
            if ok:
                return dict(status="NUMERIC_INDEX_BRACKET",gap=gap,runs=runs,relative_agreement=agreement,
                            brackets=brackets,seconds=time.perf_counter()-begin)
        return dict(status="WITHHELD_INDEX",runs=runs,relative_agreement=agreement,brackets=brackets,
                    seconds=time.perf_counter()-begin)
    except (ValueError,RuntimeError,MemoryError,ArithmeticError) as error:
        return dict(status="FAILED",reason=repr(error),runs=runs,brackets=brackets,seconds=time.perf_counter()-begin)


def safe_fallback(n,edges):
    result=fast_candidate(n,edges)
    if result["status"]=="NUMERIC_INDEX_BRACKET":
        return dict(selected="fast",candidate=result)
    return dict(selected="N02_fallback",candidate=result,reference=verified_gap(n,edges))


def run(root,case,tag,output):
    enforce_resources()
    root=safe_root(root)
    if not headroom(root)["ok"]:
        raise RuntimeError("resource headroom insufficient")
    task,folder,files,source=verify_fixture(root,case,tag)
    snapshot=folder/f"g7-{tag}.npz"
    receipt_path=Path(output)/f"case{case}-{tag}-cached.receipt.json"
    full=json.loads(receipt_path.read_bytes())
    if full["status"]!="COMPUTED" or full["identity"]["source"]!=source:
        raise ValueError("full corrected receipt/source mismatch")
    n02=full["relaxation"]
    if n02["status"]!="NUMERIC_INDEX_BRACKET":
        raise ValueError("N02 numerical bracket unavailable")
    controls=certificate.exact_controls()
    if any(row["wrong"] for row in controls):
        raise ValueError("exact small controls failed")
    with np.load(snapshot,allow_pickle=False) as arrays:
        n=int(arrays["n"]);edges=np.asarray(arrays["edges"],dtype="<i8")
    candidate=fast_candidate(n,edges)
    del edges
    candidate["peak_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    candidate_match=(candidate["status"]=="NUMERIC_INDEX_BRACKET"
                     and abs(candidate["gap"]/n02["gap"]-1)<=1e-7)
    result=dict(case=case,tag=tag,source=source,cached_receipt_sha256=sha(receipt_path),
                exact_controls=controls,n02_gap=n02["gap"],n02_seconds=n02["seconds"],
                fast_candidate=candidate,fast_agrees_n02=bool(candidate_match),endpoints=[])
    target=Path(output)/f"case{case}-{tag}-gap-certificate.json"
    if target.exists():
        raise ValueError("certificate evidence already exists")
    write_json(target,result)
    bracket=n02["brackets"][-1]
    for side in ("lower","upper"):
        threshold=bracket[side]
        resources=headroom(root)
        if not resources["ok"]:
            endpoint=dict(status="NOT_RUN_RESOURCES")
        else:
            try:
                process=subprocess.run([sys.executable,str(Path(certificate_extension.__file__)),"worker",
                                        str(snapshot),source["snapshot_sha256"],repr(threshold)],
                                       capture_output=True,text=True,timeout=180,check=True)
                endpoint=json.loads(process.stdout)
            except subprocess.TimeoutExpired:
                endpoint=dict(status="TIMEOUT",timeout=180)
            except subprocess.CalledProcessError as error:
                endpoint=dict(status="FAILED",returncode=error.returncode,stderr=error.stderr[-4000:])
        endpoint.update(side=side,threshold=threshold,headroom=resources)
        endpoint["receipt_sha256"]=digest(endpoint)
        result["endpoints"].append(endpoint)
        write_json(target,result)
        print(case,tag,side,endpoint["status"],endpoint.get("bound",{}).get("approximate"),flush=True)
    lo,hi=result["endpoints"]
    success=lo["status"]==hi["status"]=="CERTIFIED" and lo["count"]==1 and hi["count"]>=2
    result["exact_status"]="CERTIFIED_INDEX_BRACKET" if success else "HELD_EXACT"
    write_json(target,result)
    print(case,tag,result["exact_status"],"fast_agrees",candidate_match,"fast_s",candidate["seconds"],flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True)
    p.add_argument("--case",type=int,required=True)
    p.add_argument("--tag",required=True)
    p.add_argument("--output",required=True)
    args=p.parse_args()
    run(args.root,args.case,args.tag,args.output)
