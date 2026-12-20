"""Independent exact reference validator for synthetic trace-worker output.

This module does not import the trace worker. It provides analytic cycle
references and a separately coded dense-transition exact diagonal for tiny
irregular controls. Its numeric gates apply to scratch calibration only.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy import sparse

TIMES=np.asarray([8,12,16,24,32,48,64,96,128,192,256,384,512],int)
MAX_CURVE_RMSE=.05
MAX_DS_RELATIVE_BIAS=.05
MAX_DS_CI_WIDTH_RELATIVE=.10

def exact_cycle(n,times=TIMES):
    k=np.arange(n,dtype=float);lam=np.cos(2*np.pi*k/n)
    return np.asarray([float(np.mean(lam**int(t))) for t in times])

def exact_irregular_diagonal(n,edges,times=TIMES):
    edges=np.asarray(edges,dtype=np.int64);u=np.r_[edges[:,0],edges[:,1]];v=np.r_[edges[:,1],edges[:,0]]
    A=sparse.coo_matrix((np.ones(len(u)),(u,v)),shape=(n,n)).tocsr();degree=np.asarray(A.sum(axis=1)).ravel()
    if np.any(degree<=0):raise ValueError("exact reference requires no isolated vertices")
    P=sparse.diags(1/degree)@A;pi=degree/degree.sum();Q=np.eye(n);out_u=[];out_s=[];wanted=set(map(int,times))
    for t in range(1,int(max(times))+1):
        Q=P@Q
        if t in wanted:
            out_u.append(float(np.trace(Q)/n));out_s.append(float(np.dot(pi,np.diag(Q))))
    return np.asarray(out_u),np.asarray(out_s)

def _ds(curve,mask,times=TIMES):
    x=np.asarray(times,float)[mask];y=np.asarray(curve,float)[mask]
    if len(x)<4 or np.any(y<=0):return None
    return float(-2*np.polyfit(np.log(x),np.log(y),1)[0])

def validate(payload,exact_uniform,exact_stationary):
    """Apply scratch gates and check worker masks against exact predeclared rule."""
    n=int(payload["n"]);times=np.asarray(payload["times"],int)
    if not np.array_equal(times,TIMES):raise ValueError("trace time grid differs from frozen scratch grid")
    exact_u=np.asarray(exact_uniform,float);exact_s=np.asarray(exact_stationary,float)
    if exact_u.shape!=times.shape or exact_s.shape!=times.shape:raise ValueError("exact curves/time shape mismatch")
    gates={};metrics={}
    for name,exact in (("uniform_source",exact_u),("stationary_weighted",exact_s)):
        source=payload[name];observed=np.asarray(source["mean128"],float)
        expected_mask=(times>=8)&(exact>=10/n);reported=np.asarray(source["mask128"],bool)
        mask_match=bool(np.array_equal(expected_mask,reported))
        rmse=float(np.sqrt(np.mean(((observed[expected_mask]-exact[expected_mask])/exact[expected_mask])**2))) if expected_mask.any() else None
        exact_ds=_ds(exact,expected_mask,times);estimated_ds=source.get("ds128");ci=source.get("ds_probe_bootstrap",{}).get("ci95")
        bias=None if exact_ds is None or estimated_ds is None else abs(float(estimated_ds)-exact_ds)/abs(exact_ds)
        width=None if exact_ds is None or ci is None else (float(ci[1])-float(ci[0]))/abs(exact_ds)
        enough=bool(expected_mask.sum()>=4)
        gates[name]={"mask_match":mask_match,"fixed_points":int(expected_mask.sum()),
            "curve_rmse_le_5pct":None if rmse is None else rmse<=MAX_CURVE_RMSE,
            "finite_ds_relative_bias_le_5pct":None if bias is None else bias<=MAX_DS_RELATIVE_BIAS,
            "finite_ds_ci_full_width_le_10pct":None if width is None else width<=MAX_DS_CI_WIDTH_RELATIVE,
            "status":"COMPUTED" if enough else "UNRESOLVED_FEWER_THAN_FOUR_FIXED_POINTS"}
        metrics[name]={"curve_relative_rmse":rmse,"exact_finite_window_ds":exact_ds,"estimated_ds":estimated_ds,
            "relative_bias":bias,"relative_ci_width":width,"bootstrap_ci95":ci}
    all_numeric=all(gates[k]["status"]=="COMPUTED" and gates[k]["mask_match"] and
        gates[k]["curve_rmse_le_5pct"] and gates[k]["finite_ds_relative_bias_le_5pct"] and
        gates[k]["finite_ds_ci_full_width_le_10pct"] for k in gates)
    return {"status":"PASS_SCRATCH_REFERENCE_GATES" if all_numeric else "UNRESOLVED_OR_FAIL_SCRATCH_REFERENCE_GATES",
        "limits":{"curve_relative_rmse":MAX_CURVE_RMSE,"finite_ds_relative_bias":MAX_DS_RELATIVE_BIAS,
            "finite_ds_ci_full_width_relative":MAX_DS_CI_WIDTH_RELATIVE},"gates":gates,"metrics":metrics,
        "scope":"synthetic scratch validation only; not a scientific E5 pass or real-row validator"}

def validate_file(path,exact_u,exact_s):
    envelope=json.loads(Path(path).read_text());return validate(envelope["payload"],exact_u,exact_s)
