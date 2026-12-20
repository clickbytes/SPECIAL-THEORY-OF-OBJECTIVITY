"""Exact-rational residual with upward-rounded comparison inverse bound."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import resource
import shutil
import sys
import tempfile
import time
import subprocess

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from native import HERE,NativeCatalog,sha,check_graph
from bigbench import headroom,enforce_resources,write_progress
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import rational_inertia,path,cycle,incidence

F=Fraction
MIN_NORMAL=sys.float_info.min


class CertificationHold(ArithmeticError):
    pass


def check_binary64():
    if (sys.float_info.radix!=2 or sys.float_info.mant_dig!=53 or sys.float_info.max_exp!=1024
            or sys.float_info.min_exp!=-1021 or np.dtype(float).itemsize!=8
            or F(math.nextafter(1.,math.inf))!=F(1)+F(1,2**52)):
        raise CertificationHold("uncertain binary64 representation")


def upper_fraction(value):
    """Round a nonnegative rational upward, with exact comparison."""
    if value<0:
        raise CertificationHold("negative comparison quantity")
    if not value:
        return 0.
    try:
        candidate=float(value)
    except OverflowError as error:
        raise CertificationHold("comparison overflow") from error
    if not math.isfinite(candidate) or candidate<MIN_NORMAL:
        raise CertificationHold("comparison overflow or subnormal/underflow")
    if F(candidate)<value:
        candidate=math.nextafter(candidate,math.inf)
    if not math.isfinite(candidate) or F(candidate)<value:
        raise CertificationHold("unable to verify upward rounding")
    return candidate


def exact_matrix(n,edges):
    degree=check_graph(n,edges).astype(np.int64)
    u,v=edges.T
    adjacency=sparse.csr_matrix((np.ones(2*len(edges),dtype=np.int64),
                                 (np.r_[u,v],np.r_[v,u])),shape=(n,n))
    lap=(sparse.diags(degree,dtype=np.int64)-adjacency).tocsr()
    if lap.dtype!=np.int64 or np.any(lap.diagonal()!=degree):
        raise CertificationHold("integer graph pencil construction failed")
    return lap,degree


def dyadic_scales(pivots):
    result=np.empty(len(pivots))
    one=F(1)
    for i,d in enumerate(pivots):
        abs_d=abs(float(d))
        if not math.isfinite(abs_d) or abs_d<MIN_NORMAL:
            raise CertificationHold("zero, subnormal or nonfinite pivot")
        _,exponent=math.frexp(abs_d)
        power=(2-exponent)//2
        try:
            r=math.ldexp(1.,power)
        except OverflowError as error:
            raise CertificationHold("dyadic scaling overflow") from error
        if not math.isfinite(r) or r<MIN_NORMAL or F(r)*F(r)*F(abs_d)<one:
            raise CertificationHold("dyadic scaling inequality failed")
        result[i]=r
    return result


def comparison_solve(matrix,fractions,rhs,*,transpose=False):
    """Upward bound for the inverse of unit-triangular I-|L-I|."""
    n=len(rhs)
    out=np.zeros(n)
    out_fraction=[F(0)]*n
    indices=range(n-1,-1,-1) if transpose else range(n)
    for i in indices:
        total=F(float(rhs[i]))
        for pos in range(matrix.indptr[i],matrix.indptr[i+1]):
            j=int(matrix.indices[pos])
            a=fractions[pos]
            if j==i or not a:
                continue
            if (j<i if transpose else j>i):
                raise CertificationHold("comparison matrix nontriangular")
            total+=abs(a)*out_fraction[j]
        out[i]=upper_fraction(total)
        out_fraction[i]=F(float(out[i]))
    return out


def residual_action(lap,degree,threshold,perm,lower,csc,rf,cf,pivots,z):
    """Exact sparse row residual and weighted absolute residual action."""
    n=len(degree)
    inverse=np.argsort(perm)
    tf=F(float(threshold))
    d=[F(float(v)) for v in pivots]
    zf=[F(float(v)) for v in z]
    weighted=np.zeros(n)
    max_row=F(0)
    nonzero=0
    for i in range(n):
        original=int(inverse[i])
        residual={}
        for pos in range(lap.indptr[original],lap.indptr[original+1]):
            j=int(lap.indices[pos])
            value=F(int(lap.data[pos]))
            if j==original:
                value-=tf*int(degree[original])
            residual[int(perm[j])]=value
        for pos in range(lower.indptr[i],lower.indptr[i+1]):
            k=int(lower.indices[pos])
            coefficient=rf[pos]*d[k]
            if not coefficient:
                continue
            for col_pos in range(csc.indptr[k],csc.indptr[k+1]):
                j=int(csc.indices[col_pos])
                term=coefficient*cf[col_pos]
                if term:
                    residual[j]=residual.get(j,F(0))-term
        row_sum=F(0); weighted_sum=F(0)
        for j,value in residual.items():
            if value:
                nonzero+=1
                magnitude=abs(value)
                row_sum+=magnitude
                weighted_sum+=magnitude*zf[j]
        max_row=max(max_row,row_sum)
        weighted[i]=upper_fraction(weighted_sum)
    return weighted,max_row,nonzero


def fraction_record(value):
    try:
        approximate=float(value)
        if not math.isfinite(approximate):
            approximate=None
    except OverflowError:
        approximate=None
    return dict(numerator=str(value.numerator),denominator=str(value.denominator),approximate=approximate)


def certify(lap,degree,threshold):
    start=time.perf_counter()
    timing={}
    try:
        check_binary64()
        if not math.isfinite(threshold):
            raise CertificationHold("invalid threshold")
        # Factor an approximate binary64 pencil. The exact pencil appears
        # only in the independently reconstructed rational residual.
        approximate=(lap.astype(float)-sparse.diags(threshold*degree.astype(float))).tocsc()
        factor=splu(approximate,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.,
                    options={"SymmetricMode":True,"Equil":False})
        perm=factor.perm_r
        if not np.array_equal(perm,factor.perm_c) or not np.array_equal(np.sort(perm),np.arange(len(degree))):
            raise CertificationHold("factor permutations not one valid congruence")
        pivots=factor.U.diagonal()
        if not np.isfinite(pivots).all() or np.any(abs(pivots)<MIN_NORMAL):
            raise CertificationHold("nonfinite, zero or subnormal pivot")
        csc=factor.L.tocsc(); csc.sum_duplicates(); csc.sort_indices()
        lower=csc.tocsr(); lower.sort_indices()
        if (lower.dtype!=np.float64 or not np.isfinite(lower.data).all()
                or not np.all(lower.diagonal()==1.)
                or np.any((lower.data!=0)&(abs(lower.data)<MIN_NORMAL))):
            raise CertificationHold("factor is not finite binary64 unit lower triangular")
        row_indices=np.repeat(np.arange(len(degree)),np.diff(lower.indptr))
        if np.any((lower.indices>row_indices)&(lower.data!=0)):
            raise CertificationHold("factor has nonzero upper entries")
        timing["factor_seconds"]=time.perf_counter()-start
        scales=dyadic_scales(pivots)
        rf=[F(float(x)) for x in lower.data]
        cf=[F(float(x)) for x in csc.data]
        # Verify the exact dyadic scale and explicit rational factor entries.
        minimum_scaled=min(F(float(r))*F(float(r))*abs(F(float(d))) for r,d in zip(scales,pivots))
        if minimum_scaled<1:
            raise CertificationHold("scaled pivot lower bound not one")
        z=comparison_solve(csc,cf,scales,transpose=True)
        timing["transpose_bound_seconds"]=time.perf_counter()-start-timing["factor_seconds"]
        vf,maximum_residual,nonzero=residual_action(lap,degree,threshold,perm,lower,csc,rf,cf,pivots,z)
        timing["exact_residual_seconds"]=time.perf_counter()-start-sum(timing.values())
        y=comparison_solve(lower,rf,vf)
        bound=max(F(float(r))*F(float(value)) for r,value in zip(scales,y))
        timing["forward_bound_seconds"]=time.perf_counter()-start-sum(timing.values())
        ok=bound<1
        return dict(status="CERTIFIED" if ok else "HELD_BOUND_GE_ONE",
                    count=int(np.sum(pivots<0)) if ok else None,
                    exact_threshold=fraction_record(F(float(threshold))),bound=fraction_record(bound),
                    exact_residual_max_row_sum=fraction_record(maximum_residual),residual_nonzero=nonzero,
                    min_scaled_diagonal=fraction_record(minimum_scaled),max_comparison_transpose=float(z.max()),
                    max_comparison_forward=float(y.max()),min_abs_pivot=float(abs(pivots).min()),
                    factor_entry_count=int(lower.nnz),permutation="verified_equal_row_and_column",
                    timing=timing,seconds=time.perf_counter()-start)
    except (CertificationHold,RuntimeError,MemoryError,ValueError,OverflowError) as error:
        return dict(status="HELD",reason=repr(error),timing=timing,seconds=time.perf_counter()-start)


def exact_controls():
    fixtures=[("K2",2,[(0,1)]),("path17",17,path(17)),("cycle24",24,cycle(24)),
              ("star32",32,[(0,i) for i in range(1,32)]),
              ("barbell24",24,[(i,j) for start in (0,12) for i in range(start,start+12)
                               for j in range(i+1,start+12)]+[(11,12)]),
              ("D",6,[(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)])]
    rows=[]
    for name,n,e in fixtures:
        lap,degree=exact_matrix(n,np.asarray(e))
        _,_,normalized,_=incidence(n,e)
        gap=float(np.linalg.eigvalsh(normalized.toarray())[1])
        values=[0.,.1,.5,1.,1.5,2.,gap*(1-1e-8),gap*(1+1e-8)]
        if name=="D":
            values.extend((.4226497308103741,1.5773502691896257))
        for t in values:
            negative,zero=rational_inertia(lap,degree,t)
            observed=certify(lap,degree,t)
            wrong=observed["status"]=="CERTIFIED" and (zero>0 or observed["count"]!=negative)
            rows.append(dict(graph=name,threshold=t,exact_negative=negative,exact_nullity=zero,
                             wrong=bool(wrong),**observed))
    return rows


def worker(snapshot,expected_sha,threshold):
    enforce_resources()
    if sha(Path(snapshot))!=expected_sha:
        raise ValueError("isolated snapshot checksum mismatch")
    with np.load(snapshot,allow_pickle=False) as arrays:
        n=int(arrays["n"]); edges=np.asarray(arrays["edges"],dtype="<i8")
    lap,degree=exact_matrix(n,edges)
    result=certify(lap,degree,float(threshold))
    result["peak_kib"]=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(result,allow_nan=False))


def run(native_root,gap_path,output,minutes):
    enforce_resources()
    deadline=time.monotonic()+minutes*60
    cat=NativeCatalog(native_root)
    n02=json.loads(Path(gap_path).read_text())
    rows=exact_controls()
    report=dict(native_release_sha256=cat.release_hash,n02_sha256=sha(Path(gap_path)),
                exact_controls=rows,fixtures=[])
    if output.exists():
        raise ValueError("refusing to overwrite N03 evidence")
    write_progress(output,report)
    if any(row["wrong"] for row in rows):
        report["status"]="WITHHELD_EXACT_CONTROL_FAILURE"
        write_progress(output,report)
        return
    selected=[r for r in n02["fixtures"] if r["root"]==0 and r["tag"]=="base"]
    assert {r["g"] for r in selected}=={6,7}
    with tempfile.TemporaryDirectory(dir=output.parent.resolve(),prefix=".certificate-scratch-") as temp:
        temp=Path(temp)
        for row in selected:
            fixture=dict(probe=row["probe"],g=row["g"],brackets=[])
            report["fixtures"].append(fixture)
            if row["status"]!="NUMERIC_INDEX_BRACKET":
                fixture["status"]="HELD_N02"
                write_progress(output,report)
                continue
            try:
                n,edges,_,ref=cat.verify_snapshot(row["probe"])
                if ref!=row["input"]:
                    raise ValueError("N03 source identity mismatch")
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
                    resources=headroom(temp)
                    while not resources["ok"] and time.monotonic()<deadline:
                        time.sleep(min(10,max(0,deadline-time.monotonic())))
                        resources=headroom(temp)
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
                    result.update(side=side,threshold=t,headroom=resources)
                    bracket["endpoints"].append(result)
                    print(row["g"],width,side,result["status"],round(result.get("seconds",0),3),
                          result.get("bound",{}).get("approximate"),flush=True)
                    write_progress(output,report)
                lower,upper=bracket["endpoints"]
                valid=(lower["status"]=="CERTIFIED" and lower["count"]==1
                       and upper["status"]=="CERTIFIED" and upper["count"]>=2)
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
