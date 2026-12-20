"""Large sparse gap comparison and guarded generalized inertia diagnostics."""
import argparse
import json
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from native import HERE,NativeCatalog,sha
from bigbench import headroom,enforce_resources,write_progress
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import incidence,gap_check,rational_inertia,path,cycle

NS=0x4e30324e
ORDERINGS=("MMD_AT_PLUS_A","MMD_ATA")
WIDTHS=(1e-4,1e-3,1e-2)


def sparse_count(lap,degree,threshold,ordering):
    start=time.perf_counter()
    a=(lap-sparse.diags(threshold*degree)).tocsc()
    max_entry=float(np.max(abs(a.data)))
    try:
        factor=splu(a,permc_spec=ordering,diag_pivot_thresh=0.,
                    options={"SymmetricMode":True,"Equil":False})
    except (MemoryError,RuntimeError,ValueError) as error:
        return dict(status="HELD",reason=repr(error),ordering=ordering,seconds=time.perf_counter()-start)
    pivots=factor.U.diagonal()
    congruent=np.array_equal(factor.perm_r,factor.perm_c)
    if not congruent or not np.isfinite(pivots).all():
        return dict(status="HELD",reason="row/column permutation mismatch or nonfinite pivot",
                    congruent=bool(congruent),ordering=ordering,seconds=time.perf_counter()-start)
    smallest=float(np.min(abs(pivots))/max_entry)
    largest=float(np.max(abs(pivots))/max_entry)
    u=factor.U; lower=factor.L
    diff=u-sparse.diags(pivots)@lower.T
    symmetry=float(np.linalg.norm(diff.data)/max(np.linalg.norm(u.data),1e-300))
    perm=factor.perm_r
    inverse=np.argsort(perm)
    rng=np.random.default_rng([NS,len(degree),0])
    action_errors=[]
    for _ in range(3):
        vec=rng.standard_normal(len(degree))
        reconstructed=lower@(u@vec)
        expected=(a@vec[perm])[inverse]
        action_errors.append(float(np.linalg.norm(reconstructed-expected)/max(np.linalg.norm(expected),1e-300)))
    backward=max(action_errors)
    valid=(1e-10<=smallest and largest<=1e8 and symmetry<=1e-10 and backward<=1e-10)
    return dict(status="RESOLVED" if valid else "HELD",count=int(np.sum(pivots<0)) if valid else None,
                ordering=ordering,congruent=True,min_scaled_pivot=smallest,max_scaled_pivot=largest,
                relative_symmetry_error=symmetry,max_relative_action_error=backward,
                lower_nnz=int(lower.nnz),upper_nnz=int(u.nnz),matrix_nnz=int(a.nnz),
                seconds=time.perf_counter()-start)


def exact_controls():
    fixtures=[("K2",2,[(0,1)]),("path17",17,path(17)),("cycle24",24,cycle(24)),
              ("star32",32,[(0,i) for i in range(1,32)]),
              ("barbell24",24,[(i,j) for start in (0,12) for i in range(start,start+12)
                               for j in range(i+1,start+12)]+[(11,12)]),
              ("D",6,[(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)])]
    rows=[]
    for name,n,e in fixtures:
        lap,degree,normalized,_=incidence(n,e)
        gap=float(np.linalg.eigvalsh(normalized.toarray())[1])
        values=[0.,.1,.5,1.,1.5,2.,gap*(1-1e-8),gap*(1+1e-8)]
        if name=="D":
            values.extend((.4226497308103741,1.5773502691896257))
        for t in values:
            exact,zero=rational_inertia(lap,degree,t)
            for ordering in ORDERINGS:
                observed=sparse_count(lap,degree,t,ordering)
                wrong=observed["status"]=="RESOLVED" and (zero>0 or observed["count"]!=exact)
                rows.append(dict(graph=name,threshold=t,exact_negative=exact,exact_nullity=zero,
                                 wrong=bool(wrong),**observed))
    return rows


def worker(snapshot,expected_sha):
    enforce_resources()
    if sha(Path(snapshot))!=expected_sha:
        raise ValueError("isolated snapshot checksum mismatch")
    with np.load(snapshot,allow_pickle=False) as arrays:
        n=int(arrays["n"]); edges=np.asarray(arrays["edges"],dtype="<i8")
    start=time.perf_counter()
    estimate=gap_check(n,edges)
    estimate_seconds=time.perf_counter()-start
    brackets=[]
    if estimate["status"]=="NUMERICALLY_RESOLVED":
        gap=estimate["gap"]
        lap,degree,_,_=incidence(n,edges)
        for width in WIDTHS:
            lower=gap*(1-width); upper=gap*(1+width)
            left=[sparse_count(lap,degree,lower,ordering) for ordering in ORDERINGS]
            right=[sparse_count(lap,degree,upper,ordering) for ordering in ORDERINGS]
            valid=(all(row["status"]=="RESOLVED" and row["count"]==1 for row in left)
                   and all(row["status"]=="RESOLVED" and row["count"]>=2 for row in right)
                   and len({row["count"] for row in right})==1)
            brackets.append(dict(relative_halfwidth=width,lower=lower,upper=upper,
                                 lower_counts=left,upper_counts=right,success=valid))
            if valid:
                break
    print(json.dumps(dict(status=("NUMERIC_INDEX_BRACKET" if brackets and brackets[-1]["success"]
                                  else "SCALAR_ONLY" if estimate["status"]=="NUMERICALLY_RESOLVED"
                                  else "WITHHELD_SCALAR"),
                          estimate=estimate,brackets=brackets,estimate_seconds=estimate_seconds,
                          seconds=time.perf_counter()-start,peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
                     allow_nan=False))


def run(native_root,benchmark_path,output,minutes):
    enforce_resources()
    deadline=time.monotonic()+minutes*60
    cat=NativeCatalog(native_root)
    benchmark=json.loads(Path(benchmark_path).read_text())
    rows=exact_controls()
    report=dict(native_release_sha256=cat.release_hash,source_benchmark_sha256=sha(Path(benchmark_path)),
                exact_controls=rows,fixtures=[])
    if output.exists():
        raise ValueError("refusing to overwrite N02 evidence")
    write_progress(output,report)
    if any(row["wrong"] for row in rows):
        report["status"]="WITHHELD_EXACT_CONTROL_FAILURE"
        write_progress(output,report)
        return
    with tempfile.TemporaryDirectory(dir=output.parent.resolve(),prefix=".gap-scratch-") as temp:
        temp=Path(temp)
        for source in benchmark["fixtures"]:
            probe=source["probe"]
            record=dict(probe=probe,g=source["g"],root=source["root"],tag=source["tag"])
            report["fixtures"].append(record)
            if "input" not in source:
                record["status"]="HELD_BENCHMARK_INPUT"
                write_progress(output,report)
                continue
            available=headroom(temp)
            while not available["ok"] and time.monotonic()<deadline:
                time.sleep(min(10,max(0,deadline-time.monotonic())))
                available=headroom(temp)
            if time.monotonic()>=deadline:
                record["status"]="NOT_RUN_BUDGET"
                write_progress(output,report)
                continue
            try:
                n,edges,_,ref=cat.verify_snapshot(probe)
                if ref!=source["input"]:
                    raise ValueError("N02 snapshot identity differs from matched benchmark")
                del edges
                snapshot=temp/"input.npz"
                shutil.copyfile(cat.root/ref["inputs"]["snapshot"]["path"],snapshot)
                assert sha(snapshot)==ref["snapshot_sha256"]
            except (ValueError,OSError,AssertionError,KeyError) as error:
                record.update(status="HELD_INPUT",reason=repr(error))
                write_progress(output,report)
                continue
            record["input"]=ref
            timeout=min(240,max(1,deadline-time.monotonic()))
            try:
                proc=subprocess.run([sys.executable,__file__,"worker",str(snapshot),ref["snapshot_sha256"]],
                                    capture_output=True,text=True,timeout=timeout,check=True)
                record.update(json.loads(proc.stdout))
            except subprocess.TimeoutExpired:
                record.update(status="TIMEOUT",timeout=timeout)
            except subprocess.CalledProcessError as error:
                record.update(status="FAILED",returncode=error.returncode,stderr=error.stderr[-4000:])
            record["headroom"]=available
            print(probe,record["status"],round(record.get("seconds",0),3),flush=True)
            write_progress(output,report)
    report["status"]="READOUT"
    write_progress(output,report)


if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        worker(*sys.argv[2:])
    else:
        p=argparse.ArgumentParser(description=__doc__)
        p.add_argument("--native-root",required=True)
        p.add_argument("--benchmark",required=True)
        p.add_argument("--output",type=Path,required=True)
        p.add_argument("--minutes",type=float,required=True)
        args=p.parse_args()
        run(args.native_root,args.benchmark,args.output,args.minutes)
