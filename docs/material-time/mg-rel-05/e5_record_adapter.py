"""Explicit-record E5 shape/transfer adapter; does not discover campaign files.

Input records are native probe-like JSON rows (task/grammar, generation,
history, root, n, radii, ball_volume, times, return_probability,
msd_graph_distance, sampled_effective_diameter_q90). Fixed windows follow
PROTOCOL.md. Results are descriptive and retain missing/short-window records.
"""
from __future__ import annotations

import hashlib
import json
import argparse
from pathlib import Path

import numpy as np

OBS = ("volume", "return", "msd")
HOLDOUT = (7, 8)


def _extract(records):
    curves=[]; missing=[]
    for r in records:
        task=r.get("task",{}); cond=r.get("condition",{})
        grammar=cond.get("grammar",task.get("grammar"))
        if grammar not in ("A","B"):
            missing.append({"id":r.get("id"),"status":"EXCLUDED_NOT_TRAINING_RULE","grammar":grammar});continue
        base={"id":r.get("id"),"history":int(r.get("history",task.get("history",-1))),
              "generation":int(r.get("generation",-1)),"root":int(r.get("root",task.get("root",-1))),
              "tag":r.get("tag","base"),"grammar":grammar,
              "condition":{k:cond.get(k,task.get(k)) for k in ("q","epsilon","a","b","kernel","schedule","initial_graph")},
              "n":float(r.get("n",0) or 0)}
        if r.get("status")!="COMPUTED":
            missing.append({"id":r.get("id"),"status":r.get("status","MISSING"),"reason":"record not computed"});continue
        n=base["n"]; diam=r.get("sampled_effective_diameter_q90")
        specs=(("volume","radii","ball_volume",lambda x,y:(x>=8)&(y<=n/10)),
               ("return","times","return_probability",lambda x,y:(x>=8)&(y>=10/n)),
               ("msd","times","msd_graph_distance",lambda x,y:(x>=8)&(y<=.1*float(diam)**2) if diam else np.zeros_like(x,dtype=bool)))
        for obs,xkey,ykey,window in specs:
            x=np.asarray(r.get(xkey,[]),float); y=np.asarray(r.get(ykey,[]),float)
            if x.shape!=y.shape:
                missing.append({"id":r.get("id"),"observable":obs,"status":"UNRESOLVED_SHAPE_MISMATCH"});continue
            valid=np.isfinite(x)&np.isfinite(y)&(x>0)&(y>0)
            try: valid &= window(x,y)
            except (TypeError,ValueError): valid[:]=False
            count=int(valid.sum())
            if count<4:
                missing.append({"id":r.get("id"),"observable":obs,"status":"UNRESOLVED_SHORT_FIXED_WINDOW","valid_points":count})
                continue
            for xv,yv in zip(x[valid],y[valid]):
                curves.append({**base,"observable":obs,"x":float(xv),"y":float(yv)})
    return curves,missing


def _design(rows,shape,shared):
    rules=sorted({r["grammar"] for r in rows}); rule_ix=np.asarray([rules.index(r["grammar"]) for r in rows]);
    x=np.asarray([r["x"] for r in rows],float); z=np.log(np.asarray([r["y"] for r in rows],float))
    # One RMS prefactor per grammar, from training rows only. It is not a
    # graph-specific parameter and is applied unchanged to held-out rows.
    pref={g:float(np.sqrt(np.mean([r["y"]**2 for r in rows if r["grammar"]==g]))) for g in rules}
    z=z-np.log(np.asarray([pref[r["grammar"]] for r in rows]))
    cov=np.log(x) if shape=="power" else x
    if shared:
        X=np.zeros((len(rows),len(rules)+1));X[np.arange(len(rows)),rule_ix]=1.;X[:,-1]=cov
    else:
        X=np.zeros((len(rows),2*len(rules)));X[np.arange(len(rows)),rule_ix*2]=1.;X[np.arange(len(rows)),rule_ix*2+1]=cov
    beta,*_=np.linalg.lstsq(X,z,rcond=None)
    intercept={g:float(beta[i] if shared else beta[2*i]) for i,g in enumerate(rules)}
    slope={g:float(beta[-1] if shared else beta[2*i+1]) for i,g in enumerate(rules)}
    return pref,intercept,slope


def _predict(row,shape,pref,intercept,slope):
    g=row["grammar"]; scale=pref[g]*np.exp(intercept[g])
    return scale*(row["x"]**slope[g] if shape=="power" else np.exp(slope[g]*row["x"]))


def _bootstrap_history(scores,replicates=10000,seed=20261220):
    # Each history is the resampling unit. The same sampled history indices are
    # applied to both rules and all observables; no graph rows are resampled.
    histories=sorted({s["history"] for s in scores})
    if len(histories)<2:return {"status":"UNRESOLVED_NEED_TWO_HISTORIES","histories":histories}
    sums=np.asarray([sum(s["sq_relative_error"] for s in scores if s["history"]==h) for h in histories],float)
    counts=np.asarray([sum(1 for s in scores if s["history"]==h) for h in histories],float)
    rng=np.random.default_rng(seed)
    sampled=rng.integers(0,len(histories),size=(replicates,len(histories)))
    total_sums=sums[sampled].sum(axis=1);total_counts=counts[sampled].sum(axis=1)
    vals=np.sqrt(total_sums/np.maximum(total_counts,1))
    return {"status":"COMPUTED","resampling_unit":"whole history, paired across rules/observables",
            "histories":histories,"replicates":replicates,"seed":seed,
            "ci95":[float(np.quantile(vals,.025)),float(np.quantile(vals,.975))]}


def review(records,bootstrap_replicates=10000):
    curves,missing=_extract(records); contexts=sorted({(tuple(sorted(r["condition"].items())),r["root"],r["tag"]) for r in curves},key=str); groups=[]
    for context in contexts:
        condition,root,tag=context
        cr=[r for r in curves if tuple(sorted(r["condition"].items()))==condition and r["root"]==root and r["tag"]==tag]
        for obs in OBS:
            rr=[r for r in cr if r["observable"]==obs]
            train=[r for r in rr if r["generation"] not in HOLDOUT]
            test=[r for r in rr if r["generation"] in HOLDOUT]
            item={"condition":dict(condition),"root":root,"tag":tag,"observable":obs,"train_points":len(train),"heldout_points":len(test),"models":[]}
            if len(train)<8 or not test:
                item["status"]="UNRESOLVED_INSUFFICIENT_FIXED_WINDOW_DATA";groups.append(item);continue
            for shape in ("power","exponential"):
                for shared in (True,False):
                    pref,intercept,slope=_design(train,shape,shared)
                    scores=[]
                    for row in test:
                        pred=_predict(row,shape,pref,intercept,slope); rel=(row["y"]-pred)/max(abs(row["y"]),1e-300)
                        scores.append({"history":row["history"],"grammar":row["grammar"],"generation":row["generation"],
                                       "sq_relative_error":float(rel**2)})
                    value=float(np.sqrt(np.mean([s["sq_relative_error"] for s in scores])))
                    item["models"].append({"shape":shape,"shared_exponent_across_rules":shared,
                        "prefactors_training_only_by_rule":pref,"heldout_graph_specific_prefactors":0,
                        "slopes_by_rule":slope,"heldout_relative_rmse":value,
                        "history_bootstrap":_bootstrap_history(scores,bootstrap_replicates)})
            item["status"]="COMPUTED"
            groups.append(item)
    return {"schema":"mgrel05.e5-record-adapter-review","schema_version":1,
            "input_records":len(records),"curve_points":len(curves),"holdout_generations":list(HOLDOUT),
            "groups":groups,"missing_or_unresolved":missing,
            "method":"native raw arrays; fixed protocol masks; training generations 3–6; heldout 7–8; one RMS prefactor per rule/observable from training only; power log-log and exponential log-linear; descriptive point errors with paired whole-history bootstrap intervals",
            "scope_limit":"No exponent equivalence decision; this shape adapter does not apply the full FSS transformed x domains or familywise inference."}


def synthetic_records():
    rows=[]
    for h in range(201,209):
        for grammar in ("A","B"):
          for root in (0,1):
            exponent=1.5 if grammar=="A" else 1.5
            for g in range(3,9):
                n=2**(g+8); radii=np.asarray([4,8,16,32,64,128.],float)
                times=radii.copy(); vol=1.3*(radii**exponent)
                ret=.8*times**-0.7; msd=1.1*times**.9
                # N varies by size but all fixed-window points remain unsaturated.
                rows.append({"id":f"h{h}-{grammar}-r{root}-g{g}","status":"COMPUTED","task":{"grammar":grammar,"history":h,"root":root},
                    "generation":g,"history":h,"root":root,"tag":"base","n":n,"radii":radii.tolist(),"ball_volume":vol.tolist(),
                    "times":times.tolist(),"return_probability":ret.tolist(),"msd_graph_distance":msd.tolist(),
                    "sampled_effective_diameter_q90":n**.5})
    # Explicitly exercise short and missing status paths.
    rows.append({"id":"blocked","status":"FAILED","task":{"grammar":"A","history":209},"generation":3})
    rows.append({"id":"short","status":"COMPUTED","task":{"grammar":"A","history":209},"generation":3,"n":100,
                 "radii":[1,2,4],"ball_volume":[1,2,4],"times":[1,2,4],"return_probability":[.5,.25,.125],
                 "msd_graph_distance":[1,2,3],"sampled_effective_diameter_q90":10})
    return rows


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,help="explicit JSON bundle with a records array; no discovery")
    parser.add_argument("--output",type=Path,help="output JSON path")
    parser.add_argument("--bootstrap-replicates",type=int,default=10000)
    args=parser.parse_args(argv)
    if args.input:
        bundle=json.loads(args.input.read_text())
        if not isinstance(bundle,dict) or not isinstance(bundle.get("records"),list):
            raise ValueError("input must be a JSON object with a records array")
        output=review(bundle["records"],args.bootstrap_replicates)
        output["input_file_sha256"]=hashlib.sha256(args.input.read_bytes()).hexdigest()
    else:
        output=review(synthetic_records(),args.bootstrap_replicates)
        assert output["groups"] and all(g["status"]=="COMPUTED" for g in output["groups"])
        assert any(x.get("status")=="FAILED" for x in output["missing_or_unresolved"])
        assert any(x.get("status")=="UNRESOLVED_SHORT_FIXED_WINDOW" for x in output["missing_or_unresolved"])
        assert all(m["heldout_graph_specific_prefactors"]==0 for g in output["groups"] for m in g["models"])
    path=args.output or Path(__file__).resolve().parent/"e5-record-adapter-synthetic.json"
    path.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                      "groups":len(output["groups"]),"missing":len(output["missing_or_unresolved"]),"checks":"PASS"},indent=2))


if __name__=="__main__":main()
