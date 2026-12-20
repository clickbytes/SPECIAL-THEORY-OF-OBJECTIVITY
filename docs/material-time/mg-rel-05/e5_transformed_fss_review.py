"""Synthetic transformed-x E5 transfer with joint whole-history refitting.

Generates native probe-shaped records only. Uses training rules A/B and a
synthetic blind rule C; no campaign rows are read. Training generations are
3–6, held-out generations 7–8. The target rule receives a pooled training
reference prefactor and no target/graph-specific fit.
"""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import numpy as np

HOLDOUT=(7,8); BETAS=(.25,.5,1.)

def _fixed_curve(row,obs):
    n=float(row["n"]); dia=float(row["sampled_effective_diameter_q90"])
    if obs=="volume":x=np.asarray(row["radii"],float);y=np.asarray(row["ball_volume"],float);mask=(x>=8)&(y<=n/10)
    elif obs=="return":x=np.asarray(row["times"],float);y=np.asarray(row["return_probability"],float);mask=(x>=8)&(y>=10/n)
    else:x=np.asarray(row["times"],float);y=np.asarray(row["msd_graph_distance"],float);mask=(x>=8)&(y<=.1*dia**2)
    mask &= np.isfinite(x)&np.isfinite(y)&(x>0)&(y>0)
    if int(mask.sum())<4:return None
    slope=float(np.polyfit(np.log(x[mask]),np.log(y[mask]),1)[0])
    dim={"volume":slope,"return":-2*slope,"msd":2/slope}[obs]
    return {"x":x[mask],"y":y[mask],"dimension":dim,"n":n,"generation":row["generation"],
            "history":row["history"],"grammar":row["grammar"],"root":row["root"]}

def _global_dimension(curves):
    by={}
    for c in curves:by.setdefault(c["n"],[]).append(c["dimension"])
    ns=np.asarray(sorted(by),float);ys=np.asarray([np.mean(by[n]) for n in ns],float)
    if len(ns)<3:return None
    alts=[]
    for beta in BETAS:
        z=ns**(-beta);coef=np.polyfit(z,ys,1);pred=np.polyval(coef,z)
        alts.append((float(np.mean((pred-ys)**2)),beta,float(coef[1])))
    _,beta,value=min(alts,key=lambda z:(z[0],z[1]))
    return {"value":value,"selected_beta":beta,"n_training_sizes":len(ns)}

def _normalize(rows,obs,dimensions):
    dH,ds,dw=(dimensions[k] for k in ("volume","return","msd"))
    out=[]
    for r in rows:
        c=_fixed_curve(r,obs)
        if c is None:continue
        if obs=="volume":xx=c["x"]/c["n"]**(1/dH); yy=c["y"]/c["n"]
        elif obs=="return":xx=c["x"]/c["n"]**(dw/dH); yy=c["y"]*c["n"]
        else:xx=c["x"]/c["n"]**(dw/dH); yy=c["y"]/c["n"]**(2/dH)
        out.append({**c,"xx":xx,"raw_y":yy})
    return out

def _prefactors(curves):
    train=[c for c in curves if c["generation"] not in HOLDOUT and c["grammar"] in ("A","B")]
    result={}
    for g in ("A","B"):
        vals=np.concatenate([c["raw_y"] for c in train if c["grammar"]==g]) if any(c["grammar"]==g for c in train) else np.array([])
        if len(vals):result[g]=float(np.sqrt(np.mean(vals**2)))
    vals=np.concatenate([c["raw_y"] for c in train]) if train else np.array([])
    if len(vals):result["C_REFERENCE"]=float(np.sqrt(np.mean(vals**2)))
    return result

def _score(curves,prefs):
    train=[c for c in curves if c["generation"] not in HOLDOUT and c["grammar"] in ("A","B")]
    held=[c for c in curves if c["generation"] in HOLDOUT and c["grammar"]=="C"]
    scores=[]
    for h in held:
        p=prefs.get("C_REFERENCE")
        if p is None:continue
        hy=h["raw_y"]/p;hx=h["xx"]
        ref=[]
        for t in train:
            lo=max(float(hx.min()),float(t["xx"].min()));hi=min(float(hx.max()),float(t["xx"].max()))
            if lo>=hi:continue
            grid=np.geomspace(lo,hi,32)
            ty=t["raw_y"]/prefs[t["grammar"]]
            ref.append((grid,np.exp(np.interp(np.log(grid),np.log(t["xx"]),np.log(ty)))))
        if not ref:continue
        lo=max([float(hx.min())]+[float(x.min()) for x,_ in ref]);hi=min([float(hx.max())]+[float(x.max()) for x,_ in ref])
        if lo>=hi:continue
        grid=np.geomspace(lo,hi,32)
        training=np.mean([np.exp(np.interp(np.log(grid),np.log(x),np.log(y))) for x,y in ref],axis=0)
        observed=np.exp(np.interp(np.log(grid),np.log(hx),np.log(hy)))
        err=float(np.sqrt(np.mean((observed-training)**2))/max(np.sqrt(np.mean(training**2)),1e-15))
        scores.append({"history":h["history"],"root":h["root"],"generation":h["generation"],"relative_rmse":err})
    return scores

def _analyse(rows):
    dimensions={}
    for obs in ("volume","return","msd"):
        fitted=[c for r in rows if r["grammar"] in ("A","B") and r["generation"] not in HOLDOUT if (c:=_fixed_curve(r,obs)) is not None]
        dimension=_global_dimension(fitted)
        if dimension is None or dimension["value"]<=0:return {"status":"UNRESOLVED_TRAINING_DIMENSION","observable":obs}
        dimensions[obs]=dimension["value"]
    curves_by={obs:_normalize(rows,obs,dimensions) for obs in ("volume","return","msd")}
    result={"status":"COMPUTED","training_dimensions":dimensions,"observables":{}}
    for obs,curves in curves_by.items():
        prefs=_prefactors(curves);scores=_score(curves,prefs)
        result["observables"][obs]={"training_prefactors":{"A":prefs.get("A"),"B":prefs.get("B")},
            "blind_rule_prefactor":"C_REFERENCE","heldout_graph_specific_prefactors":0,
            "heldout_common_domain_scores":scores,"heldout_mean_relative_rmse":float(np.mean([s["relative_rmse"] for s in scores])) if scores else None}
    return result

def _bootstrap(rows,reps=200,seed=20261220):
    histories=sorted({r["history"] for r in rows});rng=np.random.default_rng(seed);by={h:[r for r in rows if r["history"]==h] for h in histories}
    output={obs:[] for obs in ("volume","return","msd")}
    for _ in range(reps):
        draw=rng.choice(histories,len(histories),replace=True)
        sample=[r for h in draw for r in by[int(h)]]
        ans=_analyse(sample)
        if ans.get("status")!="COMPUTED":continue
        for obs in output:
            value=ans["observables"][obs]["heldout_mean_relative_rmse"]
            if value is not None:output[obs].append(value)
    return {obs:{"valid_replicates":len(v),"ci95":[float(np.quantile(v,.025)),float(np.quantile(v,.975))] if v else None,
                 "resampling_unit":"whole history; training dimensions and prefactors refit each replicate"} for obs,v in output.items()}

def synthetic_records():
    rows=[];radii=np.asarray([8,16,32,64,128,256,512.]);times=radii.copy()
    for h in range(201,209):
        dh=1.5+((h%3)-1)*.008;dw=2.+((h%2)-.5)*.01;ds=2*dh/dw
        for grammar in ("A","B","C"):
          for root in (0,1):
            amp={"A":1.,"B":1.2,"C":1.1}[grammar]
            for g in range(3,9):
                n=float(2**(g+12));vol=amp*n*(radii/n**(1/dh))**dh
                ret=amp/n*(times/n**(dw/dh))**(-ds/2)
                msd=amp*n**(2/dh)*(times/n**(dw/dh))**(2/dw)
                rows.append({"grammar":grammar,"root":root,"history":h,"generation":g,"n":n,
                    "sampled_effective_diameter_q90":n**(1/dh),"radii":radii.tolist(),"ball_volume":vol.tolist(),
                    "times":times.tolist(),"return_probability":ret.tolist(),"msd_graph_distance":msd.tolist()})
    return rows

def main():
    rows=synthetic_records();point=_analyse(rows);boot=_bootstrap(rows)
    assert point["status"]=="COMPUTED" and all(len(point["observables"][o]["heldout_common_domain_scores"])>0 for o in point["observables"])
    assert all(x["valid_replicates"]==200 for x in boot.values())
    assert all(point["observables"][o]["heldout_graph_specific_prefactors"]==0 for o in point["observables"])
    out={"schema":"mgrel05.e5-transformed-fss-synthetic-review","schema_version":1,
         "scope":"synthetic only; A/B train, C synthetic holdout; no campaign data",
         "fixed_windows":"protocol masks; >=4 valid points","train_generations":[3,4,5,6],"holdout_generations":[7,8],
         "point_analysis":point,"joint_whole_history_refit_bootstrap":boot,
         "checks":{"transformed_common_domains_computed":True,"one_training_prefactor_per_rule":True,
                   "blind_prefactor_uses_training_reference":True,"history_bootstrap_refits_training":True}}
    path=Path(__file__).resolve().parent/"e5-transformed-fss-synthetic.json";path.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"checks":out["checks"]},indent=2))

if __name__=="__main__":main()
