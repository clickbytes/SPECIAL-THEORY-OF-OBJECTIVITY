"""Chronological enriched passive far/short rare-case forecast."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

import numpy as np
from scipy.stats import hypergeom,binomtest

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G-fresh"))
from fresh import select,edits_for
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import Growth,Draws,digest,switched,reduce_modules,assemble,gap,quadratic_gap,old_mode
sys.path.insert(0,str(HERE.parent/"next-decision-G-pole"))
from pole import BlockReducer,Q

NS=0x47524152
N=128
BANDS=("short","far")
CAPS={"negative":16,"near":8,"strong":8}


def atomic(path,data):
    text=json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if path.exists():assert path.read_text()==text
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(".tmp");tmp.write_text(text);tmp.replace(path)


def draws(h,g):
    rng=[np.random.default_rng([NS,h,s]) for s in range(4)]
    size=(6**g-1)//5
    return Draws(np.array([rng[0].integers(1+5*i) for i in range(size)]),
                 *(s.random(size) for s in rng[1:]))


def predict(control,stream,choice):
    original=np.asarray(control.edges,dtype="<i4")
    control.grow(stream,5)
    modules=reduce_modules(stream.slots,control.births)
    results=[]
    for arm in BANDS:
        raw=switched(original,edits_for(choice,arm))
        K0,H0,_=old_mode(raw);K,H,J=assemble(raw,modules,len(K0))
        lam=gap(K,H)[0];quad=quadratic_gap(K,H,J,lam)
        results.append(dict(arm=arm,edges3_sha256=digest(raw.tobytes()),gap3=gap(K0,H0)[0],
                            harmonic5=lam,quadratic5=quad))
    return dict(control5_sha256=digest(np.asarray(control.edges,dtype="<i4").tobytes()),
                slots5_sha256=digest(stream.slots.astype("<i4").tobytes()),
                births5_sha256=digest(bytes(control.births)),arms=results)


def predict_pair(h):
    stream=draws(h,5)
    roots=[];controls={}
    for root in (0,1):
        try:
            control,choice=select(h,root,stream)
            controls[root]=control
            roots.append(dict(root=root,choice=choice,status="SELECTED" if choice["passed"] else "INELIGIBLE"))
        except Exception as exc:
            roots.append(dict(root=root,status="TECHNICAL",kind=type(exc).__name__,error=str(exc)))
    eligible=all(r["status"]=="SELECTED" for r in roots)
    if eligible:
        for r in roots:
            try:r["prediction"]=predict(controls[r["root"]],stream,r["choice"])
            except Exception as exc:r.update(status="TECHNICAL",kind=type(exc).__name__,error=str(exc))
    result=dict(h=h,namespace=NS,choice_eligible=eligible,roots=roots)
    if eligible and all(r["status"]=="SELECTED" for r in roots):
        scores={}
        for key in ("harmonic5","quadratic5","gap3"):
            values=[np.log(r["prediction"]["arms"][1][key]/r["prediction"]["arms"][0][key]) for r in roots]
            scores[key]=float(np.mean(values))
        x=scores["harmonic5"]
        result.update(status="PREDICTED",scores=scores,stratum="negative" if x<-1e-12 else "near" if x<=np.log(1.1) else "strong")
    else:result["status"]="INELIGIBLE_OR_TECHNICAL"
    return result


def prepare(output):
    rows=[]
    for h in range(1,N+1):
        path=output/"predictions"/f"h{h:03d}.json"
        if path.exists():
            result=json.loads(path.read_text())
            assert result["h"]==h and result["namespace"]==NS
        else:
            result=predict_pair(h);atomic(path,result)
        rows.append(result)
        print("prediction",h,result["status"],result.get("stratum"),flush=True)
    rng=np.random.default_rng([NS,12345,30])
    strata={}
    for stratum,cap in CAPS.items():
        ids=[r["h"] for r in rows if r.get("stratum")==stratum]
        size=len(ids);n=min(cap,size)
        chosen=sorted(map(int,rng.choice(ids,size=n,replace=False))) if n<size else ids
        strata[stratum]=dict(population_ids=ids,selected_ids=chosen,N=size,n=n,inclusion_probability=n/size if size else None)
    atomic(output/"prediction-index.json",dict(namespace=NS,attempted=N,
           predictions=[dict(h=r["h"],status=r["status"],sha256=digest((output/"predictions"/f"h{r['h']:03d}.json").read_bytes())) for r in rows],
           strata=strata))


def target_pair(prediction,gap_check,reducer):
    h=prediction["h"];stream=draws(h,6);rows=[]
    for r in prediction["roots"]:
        root=r["root"]
        try:
            control=Growth(root);control.grow(stream,3)
            original=np.asarray(control.edges,dtype="<i4")
            assert digest(original.tobytes())==r["choice"]["edges_sha256"]
            control.grow(stream,5)
            assert digest(np.asarray(control.edges,dtype="<i4").tobytes())==r["prediction"]["control5_sha256"]
            assert digest(bytes(control.births))==r["prediction"]["births5_sha256"]
            assert digest(stream.slots[:len(control.births)].astype("<i4").tobytes())==r["prediction"]["slots5_sha256"]
            control.grow(stream,6)
            results=[]
            for arm in BANDS:
                result=dict(arm=arm)
                try:
                    raw=switched(original,edits_for(r["choice"],arm))
                    old=next(x for x in r["prediction"]["arms"] if x["arm"]==arm)
                    assert digest(raw.tobytes())==old["edges3_sha256"]
                    net=Growth(root);net.grow(stream,3)
                    net.edges=[tuple(e) for e in raw.tolist()];net.reindex(len(net.incident))
                    net.grow(stream,6,control.births)
                    edges=np.asarray(net.edges,dtype="<i4")
                    measured=gap_check(int(edges.max())+1,edges)
                    measured["edges_sha256"]=digest(edges.tobytes())
                    if measured["status"]=="NUMERICALLY_RESOLVED":
                        low,lp=reducer.count(stream.slots,np.asarray(control.births),43,raw,measured["gap"]*(1-1e-4))
                        high,hp=reducer.count(stream.slots,np.asarray(control.births),43,raw,measured["gap"]*(1+1e-4))
                        measured.update(inertia_lower=low,inertia_upper=high,min_pivot=min(lp,hp))
                        if low!=1 or high is None or high<2:measured["status"]="WITHHELD_INERTIA"
                    result.update(measured)
                except Exception as exc:
                    result.update(status="TECHNICAL",kind=type(exc).__name__,error=str(exc))
                results.append(result)
            rows.append(dict(root=root,arms=results))
        except Exception as exc:
            rows.append(dict(root=root,status="TECHNICAL",kind=type(exc).__name__,error=str(exc),arms=[]))
    complete=len(rows)==2 and all(len(r["arms"])==2 and all(a["status"]=="NUMERICALLY_RESOLVED" for a in r["arms"]) for r in rows)
    out=dict(h=h,stratum=prediction["stratum"],complete=complete,roots=rows)
    if complete:
        out["actual"]=float(np.mean([np.log(r["arms"][1]["gap"]/r["arms"][0]["gap"]) for r in rows]))
    return out


def targets(output):
    index_path=output/"prediction-index.json"
    assert (output/"PREDICTIONS.sha256").read_text().split()[0]==digest(index_path.read_bytes())
    index=json.loads(index_path.read_text())
    selected=sorted(h for s in index["strata"].values() for h in s["selected_ids"])
    assert len(set(selected))==len(selected)<=32
    receipts={r["h"]:r for r in index["predictions"]}
    with tempfile.TemporaryDirectory() as temp:
        os.environ["MGREL_N01_OUTPUT"]=temp
        sys.path.insert(0,str(HERE.parent/"next-decision-N"))
        from admissibility import gap_check
        reducer=BlockReducer(Q/"elimination.cpp",temp)
        for h in selected:
            path=output/"predictions"/f"h{h:03d}.json"
            assert digest(path.read_bytes())==receipts[h]["sha256"]
            pred=json.loads(path.read_text());assert pred["status"]=="PREDICTED"
            result_path=output/"targets"/f"h{h:03d}.json"
            if not result_path.exists():
                result=target_pair(pred,gap_check,reducer)
                result["prediction_sha256"]=receipts[h]["sha256"]
                atomic(result_path,result)
            else:result=json.loads(result_path.read_text())
            print("target",h,result["stratum"],result["complete"],flush=True)


def finite_count_interval(N,n,k,alpha=.05/3):
    if N==0:return [0,0]
    if n==0:return [0,N]
    if n==N:return [k,k]
    allowed=[K for K in range(k,N-n+k+1) if hypergeom.cdf(k,N,K,n)>=alpha/2 and hypergeom.sf(k-1,N,K,n)>=alpha/2]
    assert allowed
    return [min(allowed),max(allowed)]


def report(output):
    index=json.loads((output/"prediction-index.json").read_text())
    summaries={};missing=[];weighted_loss={k:0. for k in ("harmonic5","quadratic5","gap3")};weighted_var={k:0. for k in weighted_loss}
    rows_count=0
    Neligible=sum(s["N"] for s in index["strata"].values())
    for name,s in index["strata"].items():
        sample=[]
        for h in s["selected_ids"]:
            pred=json.loads((output/"predictions"/f"h{h:03d}.json").read_text())
            result=json.loads((output/"targets"/f"h{h:03d}.json").read_text())
            if not result["complete"]:
                missing.append(h);continue
            sample.append(dict(h=h,actual=result["actual"],scores=pred["scores"]))
        negative=sum(r["actual"]<-1e-12 for r in sample)
        row=dict(N=s["N"],n=s["n"],complete=len(sample),observed_adverse=negative,rows=sample)
        if len(sample)==s["n"]:
            row["finite_population_adverse_interval"]=finite_count_interval(s["N"],s["n"],negative)
            row["HT_adverse"]=negative/s["inclusion_probability"] if s["N"] else 0
            if sample:
                row["stratum_rmse"]={}
                for k in weighted_loss:
                    loss=np.array([(r["scores"][k]-r["actual"])**2 for r in sample])
                    row["stratum_rmse"][k]=float(np.sqrt(loss.mean()))
                    weighted_loss[k]+=float(loss.sum()/s["inclusion_probability"])
                    if s["n"]<s["N"]:
                        assert s["n"]>1
                        weighted_var[k]+=float((s["N"]**2)*(1-s["inclusion_probability"])*loss.var(ddof=1)/s["n"])
        summaries[name]=row
        rows_count+=len(sample)
    all_predictions=[json.loads((output/"predictions"/f"h{h:03d}.json").read_text()) for h in range(1,N+1)]
    choice_eligible=sum(r["choice_eligible"] for r in all_predictions)
    technical=[r["h"] for r in all_predictions if any(x["status"]=="TECHNICAL" for x in r["roots"])]
    ci=binomtest(Neligible,N).proportion_ci(method="exact")
    result=dict(attempted=N,eligible_predicted=Neligible,choice_eligible=choice_eligible,technical_predictions=technical,
                eligible_predicted_fraction_interval95=[ci.low,ci.high],selected=sum(s["n"] for s in index["strata"].values()),
                complete=rows_count,missing=missing,strata=summaries,status="INCOMPLETE" if missing else "EXPLORATORY")
    if not missing:
        tp=summaries["negative"]["HT_adverse"]
        fn=sum(summaries[k]["HT_adverse"] for k in ("near","strong"))
        low_tp,high_tp=summaries["negative"]["finite_population_adverse_interval"]
        low_fn=sum(summaries[k]["finite_population_adverse_interval"][0] for k in ("near","strong"))
        high_fn=sum(summaries[k]["finite_population_adverse_interval"][1] for k in ("near","strong"))
        result.update(HT_adverse=tp+fn,HT_true_positive=tp,HT_false_negative=fn,
                      HT_sensitivity=tp/(tp+fn) if tp+fn else None,
                      finite_population_adverse_interval=[low_tp+low_fn,high_tp+high_fn],
                      finite_population_sensitivity_interval=[low_tp/(low_tp+high_fn) if low_tp+high_fn else None,
                                   high_tp/(high_tp+low_fn) if high_tp+low_fn else None],
                      finite_population_negative_precision_interval=[low_tp/summaries["negative"]["N"],high_tp/summaries["negative"]["N"]] if summaries["negative"]["N"] else None,
                      HT_rmse={k:float(np.sqrt(v/Neligible)) for k,v in weighted_loss.items()} if Neligible else {},
                      HT_rmse_design_normal_ci95={k:[float(np.sqrt(max(0,(v-1.96*np.sqrt(weighted_var[k]))/Neligible))),
                                                      float(np.sqrt(max(0,(v+1.96*np.sqrt(weighted_var[k]))/Neligible)))]
                                                for k,v in weighted_loss.items()} if Neligible else {},
                      zero_adverse_possible=low_tp+low_fn==0)
    atomic(output/"report.json",result)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=("prepare","targets","report"))
    parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args()
    globals()[args.stage](args.out)
