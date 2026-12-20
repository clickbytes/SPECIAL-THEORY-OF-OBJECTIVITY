"""Optimized exact-equivalent E5 transformed-x bootstrap (synthetic only).

Imports the unmodified analysis-only reference and preserves its history draw
sequence and interpolation semantics while batching the training-curve
interpolations. No campaign files are read.
"""
from __future__ import annotations
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import e5_transformed_fss_review as ref

def _score_fast(curves,prefs):
    train=[c for c in curves if c["generation"] not in ref.HOLDOUT and c["grammar"] in ("A","B")]
    held=[c for c in curves if c["generation"] in ref.HOLDOUT and c["grammar"]=="C"]
    if not train:return [],[{"history":h["history"],"root":h["root"],"generation":h["generation"],"status":"UNRESOLVED_NO_TRAINING_REFERENCE"} for h in held]
    tx=np.asarray([np.log(c["xx"]) for c in train],dtype=object)
    ty=np.asarray([np.log(c["raw_y"])-np.log(prefs[c["grammar"]]) for c in train],dtype=object)
    tlo=np.asarray([float(x[0]) for x in tx]);thi=np.asarray([float(x[-1]) for x in tx])
    lengths=np.asarray([len(x) for x in tx],int);maxlen=int(lengths.max())
    xpad=np.full((len(train),maxlen),np.inf);ypad=np.zeros((len(train),maxlen))
    for i,(x,y) in enumerate(zip(tx,ty)):
        xpad[i,:len(x)]=x;ypad[i,:len(y)]=y
        if len(y)<maxlen:ypad[i,len(y):]=y[-1]
    scores=[];unresolved=[]
    for h in held:
        hx=np.log(h["xx"]);lo=np.maximum(float(hx.min()),tlo);hi=np.minimum(float(hx.max()),thi);keep=lo<hi
        if not np.any(keep):
            unresolved.append({"history":h["history"],"root":h["root"],"generation":h["generation"],"status":"UNRESOLVED_NO_COMMON_DOMAIN"});continue
        low=float(max(hx.min(),lo[keep].max()));high=float(min(hx.max(),hi[keep].min()))
        if low>=high:
            unresolved.append({"history":h["history"],"root":h["root"],"generation":h["generation"],"status":"UNRESOLVED_NO_COMMON_DOMAIN"});continue
        # Match the reference's two interpolation stages exactly: first each
        # train curve is interpolated on its own heldout-overlap geomspace,
        # then that sampled curve is interpolated on the common overlap grid.
        xx=xpad[keep];yy=ypad[keep];ll=lengths[keep];low1=lo[keep];high1=hi[keep]
        grid1=low1[:,None]+(high1-low1)[:,None]*np.linspace(0.,1.,32)[None,:]
        indices=(grid1[:,None,:]>=xx[:,:,None]).sum(axis=1)-1
        indices=np.maximum(0,np.minimum(indices,ll[:,None]-2));row=np.arange(len(xx))[:,None]
        x0=xx[row,indices];x1=xx[row,indices+1];y0=yy[row,indices];y1=yy[row,indices+1]
        frac=(grid1-x0)/(x1-x0);stage1=y0+frac*(y1-y0)
        grid=np.linspace(low,high,32)
        position=(grid[None,:]-low1[:,None])/(high1-low1)[:,None]*31.
        left=np.maximum(0,np.minimum(30,np.floor(position).astype(int)));frac2=position-left
        stage2=stage1[row,left]+frac2*(stage1[row,left+1]-stage1[row,left])
        training=np.mean(np.exp(stage2),axis=0)
        hy=h["raw_y"]/prefs["C_REFERENCE"]
        observed=np.exp(np.interp(grid,hx,np.log(hy)))
        err=float(np.sqrt(np.mean((observed-training)**2))/max(np.sqrt(np.mean(training**2)),1e-15))
        scores.append({"history":h["history"],"root":h["root"],"generation":h["generation"],"relative_rmse":err,
                       "training_reference_curve_count":int(keep.sum())})
    return scores,unresolved

def _prepare(rows):
    out=[]
    for r in rows:
        fitted={obs:ref._fixed_curve(r,obs) for obs in ("volume","return","msd")}
        out.append({"row":r,"curves":fitted})
    return out

def _synthetic_records_with_coverage_controls():
    rows=ref.synthetic_records()
    # Keep explicit failure classes in the method fixture. The three-point row
    # fails fixed-window minimums; the large-N row has valid curves but no
    # transformed-x overlap with the training sizes. Both are excluded from
    # scoring and must remain visible in coverage output.
    rows.append({"grammar":"C","root":2,"history":201,"generation":7,"n":2**20,
        "sampled_effective_diameter_q90":1024.,"radii":[8,16,32],"ball_volume":[8.,16.,32.],
        "times":[8,16,32],"return_probability":[.2,.15,.1],"msd_graph_distance":[8.,16.,32.]})
    n=float(2**60);dh=1.5;dw=2.;ds=2*dh/dw;rad=np.asarray([8,16,32,64,128,256,512.]);t=rad.copy()
    rows.append({"grammar":"C","root":3,"history":201,"generation":7,"n":n,
        "sampled_effective_diameter_q90":n**(1/dh),"radii":rad.tolist(),
        "ball_volume":(n*(rad/n**(1/dh))**dh).tolist(),"times":t.tolist(),
        "return_probability":(1/n*(t/n**(dw/dh))**(-ds/2)).tolist(),
        "msd_graph_distance":(n**(2/dh)*(t/n**(dw/dh))**(2/dw)).tolist()})
    return rows

def _normalise_prepared(entries,obs,dimensions):
    dH,ds,dw=(dimensions[k] for k in ("volume","return","msd"));out=[]
    for entry in entries:
        c=entry["curves"].get(obs)
        if c is None:continue
        r=entry["row"]
        if obs=="volume":xx=c["x"]/c["n"]**(1/dH);yy=c["y"]/c["n"]
        elif obs=="return":xx=c["x"]/c["n"]**(dw/dH);yy=c["y"]*c["n"]
        else:xx=c["x"]/c["n"]**(dw/dH);yy=c["y"]/c["n"]**(2/dH)
        out.append({**c,"xx":xx,"raw_y":yy,"generation":r["generation"],"grammar":r["grammar"],
                    "history":r["history"],"root":r["root"]})
    return out

def _analyse_prepared(entries):
    dimensions={}
    for obs in ("volume","return","msd"):
        fitted=[e["curves"][obs] for e in entries if e["row"]["grammar"] in ("A","B") and
                e["row"]["generation"] not in ref.HOLDOUT and e["curves"].get(obs) is not None]
        dim=ref._global_dimension(fitted)
        if dim is None or dim["value"]<=0:return {"status":"UNRESOLVED_TRAINING_DIMENSION","observable":obs}
        dimensions[obs]=dim["value"]
    output={"status":"COMPUTED","training_dimensions":dimensions,"observables":{}}
    for obs in ("volume","return","msd"):
        curves=_normalise_prepared(entries,obs,dimensions);prefs=ref._prefactors(curves);scores,unresolved=_score_fast(curves,prefs)
        expected=[e for e in entries if e["row"]["grammar"]=="C" and e["row"]["generation"] in ref.HOLDOUT]
        valid=[e for e in expected if e["curves"].get(obs) is not None]
        scored={(s["history"],s["root"],s["generation"]) for s in scores}
        invalid=[{"history":e["row"]["history"],"root":e["row"]["root"],"generation":e["row"]["generation"],
                  "status":"UNRESOLVED_SHORT_FIXED_WINDOW"} for e in expected if e["curves"].get(obs) is None]
        output["observables"][obs]={"heldout_scores":scores,
            "heldout_mean_relative_rmse":float(np.mean([s["relative_rmse"] for s in scores])) if scores else None,
            "coverage":{"expected_heldout_graph_rows":len(expected),"fixed_window_valid_rows":len(valid),
                "scored_rows":len(scores),"unresolved_rows":invalid+unresolved,
                "training_reference_curve_count_min":min([s["training_reference_curve_count"] for s in scores],default=0),
                "training_reference_curve_count_max":max([s["training_reference_curve_count"] for s in scores],default=0),
                "support_note":"counts are reported; no single-reference case is promoted to an equivalence or transfer pass"}}
    return output

def _bootstrap_fast(rows,reps=200,seed=20261220):
    prepared=_prepare(rows);histories=sorted({e["row"]["history"] for e in prepared});rng=np.random.default_rng(seed)
    by={h:[e for e in prepared if e["row"]["history"]==h] for h in histories}
    vals={o:[] for o in ("volume","return","msd")}
    for draw in rng.choice(histories,size=(reps,len(histories)),replace=True):
        sampled=[e for h in draw for e in by[int(h)]];result=_analyse_prepared(sampled)
        for obs in vals:
            value=result["observables"][obs]["heldout_mean_relative_rmse"]
            if value is not None:vals[obs].append(value)
    return {obs:{"valid_replicates":len(v),"ci95":[float(np.quantile(v,.025)),float(np.quantile(v,.975))] if v else None,
                 "mean":float(np.mean(v)) if v else None} for obs,v in vals.items()}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--replicates",type=int,default=200)
    parser.add_argument("--output",type=Path);args=parser.parse_args(argv)
    rows=_synthetic_records_with_coverage_controls();start=time.perf_counter();boot=_bootstrap_fast(rows,reps=args.replicates);elapsed=time.perf_counter()-start
    source=Path(__file__).resolve().parent/"e5-transformed-fss-synthetic.json"
    if args.replicates==200:
        reference=json.loads(source.read_text())["joint_whole_history_refit_bootstrap"]
        parity={obs:bool(np.allclose(boot[obs]["ci95"],reference[obs]["ci95"],rtol=0.,atol=2e-14)) for obs in boot}
        if not all(parity.values()):raise AssertionError(f"optimized bootstrap differs from reference CIs: {parity}")
    else:parity={"status":"NOT_COMPARED_REFERENCE_REPLICATE_COUNT_DIFFERENT"}
    point=_analyse_prepared(_prepare(rows))
    result={"schema":"mgrel05.e5-transformed-fss-optimized","schema_version":1,
        "scope":f"synthetic-only, {args.replicates} whole-history refit draws; numeric intervals only",
        "reference_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "point_analysis_coverage":{o:point["observables"][o]["coverage"] for o in point["observables"]},
        "bootstrap":boot,"elapsed_seconds":elapsed,"checks":{"reference_ci_parity":parity,
            "paired_whole_history_refit_retained":True,"heldout_prefactor_fit_absent":True}}
    path=args.output or Path(__file__).resolve().parent/f"e5-transformed-fss-optimized-{args.replicates}.json";path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"elapsed_seconds":elapsed,"bootstrap":boot},indent=2))

if __name__=="__main__":main()
