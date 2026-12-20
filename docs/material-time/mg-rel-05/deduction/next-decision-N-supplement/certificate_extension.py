"""N03-R2: additional exact certificates with sparse-factor witness hashes."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from native import HERE,NativeCatalog,sha,digest
from bigbench import headroom,enforce_resources,write_progress
import certificate as cert


def binary_hash(values,dtype):
    return hashlib.sha256(np.ascontiguousarray(values,dtype=dtype).tobytes()).hexdigest()


def capture_factor(factor):
    # Copy before canonicalizing; do not modify the factor used by the
    # original certificate routine.
    lower=factor.L.tocsc(copy=True)
    lower.sum_duplicates(); lower.sort_indices()
    witness=dict(shape=list(lower.shape),
                 row_perm_sha256=binary_hash(factor.perm_r,"<i8"),
                 column_perm_sha256=binary_hash(factor.perm_c,"<i8"),
                 lower_indices_sha256=binary_hash(lower.indices,"<i8"),
                 lower_indptr_sha256=binary_hash(lower.indptr,"<i8"),
                 lower_data_sha256=binary_hash(lower.data,"<f8"),
                 upper_diagonal_sha256=binary_hash(factor.U.diagonal(),"<f8"))
    witness["factor_witness_sha256"]=digest(witness)
    return witness


def worker(snapshot,expected_sha,threshold):
    enforce_resources()
    if sha(Path(snapshot))!=expected_sha:
        raise ValueError("isolated snapshot checksum mismatch")
    with np.load(snapshot,allow_pickle=False) as arrays:
        n=int(arrays["n"]); edges=np.asarray(arrays["edges"],dtype="<i8")
    lap,degree=cert.exact_matrix(n,edges)
    witness={}
    original=cert.splu
    def wrapped(*args,**kwargs):
        factor=original(*args,**kwargs)
        witness.update(capture_factor(factor))
        return factor
    cert.splu=wrapped
    try:
        result=cert.certify(lap,degree,float(threshold))
    finally:
        cert.splu=original
    result["factor_witness"]=witness
    result["peak_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(result,allow_nan=False))


def run(native_root,gap_path,output,minutes):
    enforce_resources()
    deadline=time.monotonic()+minutes*60
    cat=NativeCatalog(native_root)
    n02=json.loads(Path(gap_path).read_text())
    rows=cert.exact_controls()
    report=dict(native_release_sha256=cat.release_hash,n02_sha256=sha(Path(gap_path)),
                original_n03_sha256=sha(HERE/"certificate-large.json"),exact_controls=rows,fixtures=[])
    if output.exists():
        raise ValueError("refusing to overwrite N03-R2 evidence")
    write_progress(output,report)
    if any(row["wrong"] for row in rows):
        report["status"]="WITHHELD_EXACT_CONTROL_FAILURE"
        write_progress(output,report)
        return
    selected=[r for r in n02["fixtures"] if not (r["root"]==0 and r["tag"]=="base")]
    assert len(selected)==6
    with tempfile.TemporaryDirectory(dir=output.parent.resolve(),prefix=".certificate-r2-scratch-") as temp:
        temp=Path(temp)
        for row in selected:
            fixture=dict(probe=row["probe"],g=row["g"],root=row["root"],tag=row["tag"],brackets=[])
            report["fixtures"].append(fixture)
            if row["status"]!="NUMERIC_INDEX_BRACKET":
                fixture["status"]="HELD_N02"
                write_progress(output,report)
                continue
            if time.monotonic()>=deadline:
                fixture["status"]="NOT_RUN_BUDGET"
                write_progress(output,report)
                continue
            try:
                n,edges,_,ref=cat.verify_snapshot(row["probe"])
                if ref!=row["input"]:
                    raise ValueError("N03-R2 source identity mismatch")
                del edges
                snapshot=temp/"input.npz"
                shutil.copyfile(cat.root/ref["inputs"]["snapshot"]["path"],snapshot)
                assert sha(snapshot)==ref["snapshot_sha256"]
            except (ValueError,OSError,AssertionError,KeyError) as error:
                fixture.update(status="HELD_INPUT",reason=repr(error))
                write_progress(output,report)
                continue
            fixture["input"]=ref
            gap=row["estimate"]["gap"]
            for width in (1e-4,1e-3,1e-2):
                bracket=dict(width=width,endpoints=[])
                fixture["brackets"].append(bracket)
                for side,t in (("lower",gap*(1-width)),("upper",gap*(1+width))):
                    available=headroom(temp)
                    while not available["ok"] and time.monotonic()<deadline:
                        time.sleep(min(10,max(0,deadline-time.monotonic())))
                        available=headroom(temp)
                    if time.monotonic()>=deadline:
                        result=dict(status="NOT_RUN_BUDGET")
                    else:
                        timeout=min(180,max(1,deadline-time.monotonic()))
                        try:
                            process=subprocess.run([sys.executable,__file__,"worker",str(snapshot),ref["snapshot_sha256"],
                                                    repr(t)],capture_output=True,text=True,timeout=timeout,check=True)
                            result=json.loads(process.stdout)
                        except subprocess.TimeoutExpired:
                            result=dict(status="TIMEOUT",timeout=timeout)
                        except subprocess.CalledProcessError as error:
                            result=dict(status="FAILED",returncode=error.returncode,stderr=error.stderr[-4000:])
                    result.update(side=side,threshold=t,headroom=available)
                    result["receipt_sha256"]=digest(result)
                    bracket["endpoints"].append(result)
                    print(row["g"],row["root"],row["tag"],width,side,result["status"],
                          round(result.get("seconds",0),3),result.get("bound",{}).get("approximate"),flush=True)
                    write_progress(output,report)
                    if result["status"] not in ("CERTIFIED","HELD_BOUND_GE_ONE"):
                        break
                valid=(len(bracket["endpoints"])==2 and bracket["endpoints"][0]["status"]=="CERTIFIED"
                       and bracket["endpoints"][0]["count"]==1 and bracket["endpoints"][1]["status"]=="CERTIFIED"
                       and bracket["endpoints"][1]["count"]>=2)
                bracket["certified"]=valid
                if valid:
                    fixture["status"]="CERTIFIED_INDEX_BRACKET"
                    break
                if not all(ep["status"] in ("CERTIFIED","HELD_BOUND_GE_ONE") for ep in bracket["endpoints"]):
                    fixture["status"]="HELD_ENDPOINT_FAILURE"
                    break
            else:
                fixture["status"]="HELD_NO_CERTIFIED_BRACKET"
            write_progress(output,report)
    report["status"]="READOUT"
    write_progress(output,report)


if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        worker(*sys.argv[2:])
    else:
        p=argparse.ArgumentParser(description=__doc__)
        p.add_argument("--native-root",required=True)
        p.add_argument("--gap",required=True)
        p.add_argument("--output",type=Path,required=True)
        p.add_argument("--minutes",type=float,required=True)
        args=p.parse_args()
        run(args.native_root,args.gap,args.output,args.minutes)
