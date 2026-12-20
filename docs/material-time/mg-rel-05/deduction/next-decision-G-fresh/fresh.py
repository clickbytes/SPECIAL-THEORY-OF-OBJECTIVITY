"""Chronological g5 untouched-prefix predictions and independent g6 targets."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

import numpy as np
from scipy.stats import binomtest

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import (digest,switched,Growth,Draws,reduce_modules,old_mode,block_scores,gap,
                   ARCHIVE)
sys.path.insert(0,str(HERE.parent/"next-decision-G"))
from replay import library
sys.path.insert(0,str(HERE.parent/"next-decision-G-prefix"))
from prefix import weighted_phi
sys.path.insert(0,str(HERE.parent/"next-decision-G-pole"))
from pole import certified_pole,bracket,BlockReducer,Q
sys.path.insert(0,str(ARCHIVE/"A3/revision"))
from redesign import assess
from recheck import check

NAMESPACE=0x474d4f44
ATTEMPTS=16
BANDS=("short","middle","far")


def atomic(path,data):
    text=json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if path.exists():
        assert path.read_text()==text, f"Existing evidence differs: {path}"
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(".tmp")
        tmp.write_text(text)
        tmp.replace(path)


def draws(h,g):
    rng=[np.random.default_rng([NAMESPACE,h,s]) for s in range(4)]
    size=(6**g-1)//5
    return Draws(np.array([rng[0].integers(1+5*i) for i in range(size)]),
                 *(s.random(size) for s in rng[1:]))


def select(h,root,stream):
    control=Growth(root);control.grow(stream,3)
    raw=np.asarray(control.edges,dtype="<i4")
    tags=np.asarray(control.tags,dtype="<i4")
    key=f"h{h}_r{root}_g3_control_"
    archive={key+"edges":raw,key+"tags":tags}
    selection=assess(archive,h,root)
    selection["passed"]=False
    if selection["feasible"]:
        selection["checks"]=dict(check(archive,selection,True))
        selection["passed"]=10*selection["span"]<=selection["Z0"]
    return control,selection


def edits_for(choice,band):
    return [tuple(map(int,t.split("-"))) for t in choice[band+"_switches"].split()]


def predict(control,stream,choice):
    initial=np.asarray(control.edges,dtype="<i4")
    _,cuts,single,_=library(initial)
    labels=list(range(len(control.incident)))
    for t in range(43,len(stream.slots)):
        first=control.edges[int(stream.slots[t])][0]
        labels.extend([labels[first]]*4)
        control.step(stream)
    raw=np.asarray(control.edges,dtype="<i4")
    mass=np.bincount(labels,weights=np.bincount(raw.ravel())).astype(int)
    pole=certified_pole(raw,len(mass))
    modules=reduce_modules(stream.slots,control.births)
    predictions=[]
    for band in BANDS:
        edited=switched(initial,edits_for(choice,band))
        K0,H0,cluster=old_mode(edited)
        values,(K,H,J,v)=block_scores(edited,modules,K0,H0,cluster,5)
        limits=bracket(K,H,J,pole["pole_bound"],values["harmonic"],values["quadratic"])
        phi=weighted_phi(cuts,edited,mass)
        predictions.append(dict(arm=band,edges3_sha256=digest(edited.tobytes()),gap3=gap(K0,H0)[0],
                                multiple5=float(phi.min()),single5=float(phi[single]),
                                harmonic5=values["harmonic"],quadratic5=values["quadratic"],**limits))
    return dict(control5_sha256=digest(raw.tobytes()),births5_sha256=digest(bytes(control.births)),
                slots5_sha256=digest(stream.slots.astype("<i4").tobytes()),**pole,arms=predictions)


def prepare(directory):
    receipts=[]
    for h in range(1,ATTEMPTS+1):
        path=directory/"predictions"/f"h{h:02d}.json"
        if path.exists():
            receipt=json.loads(path.read_text())
            assert receipt["h"]==h and receipt["namespace"]==NAMESPACE
        else:
            stream=draws(h,5)
            roots=[]
            controls={}
            # Both roots' edit choices fixed before observing g5 control growth.
            for root in (0,1):
                try:
                    network,choice=select(h,root,stream)
                    controls[root]=network
                    roots.append(dict(root=root,choice=choice,status="SELECTED" if choice["passed"] else "INELIGIBLE"))
                except Exception as exc:
                    roots.append(dict(root=root,status="TECHNICAL",error=str(exc),kind=type(exc).__name__))
            eligible=all(r["status"]=="SELECTED" for r in roots)
            if eligible:
                for r in roots:
                    try:
                        r["prediction"]=predict(controls[r["root"]],stream,r["choice"])
                    except Exception as exc:
                        r["status"]="TECHNICAL"
                        r["error"]=str(exc)
                        r["kind"]=type(exc).__name__
            receipt=dict(h=h,namespace=NAMESPACE,eligible=eligible,roots=roots)
            atomic(path,receipt)
        receipts.append(receipt)
        print("prediction",h,[r["status"] for r in receipt["roots"]],flush=True)
    atomic(directory/"prediction-index.json",dict(namespace=NAMESPACE,attempts=ATTEMPTS,
                histories=[dict(h=r["h"],eligible=r["eligible"],
                                sha256=digest((directory/"predictions"/f"h{r['h']:02d}.json").read_bytes()))
                           for r in receipts]))


def target_history(prediction,gap_check,reducer):
    h=prediction["h"]
    out=dict(h=h,namespace=NAMESPACE,eligible=prediction["eligible"],roots=[])
    if not prediction["eligible"] or any(r["status"]!="SELECTED" for r in prediction["roots"]):
        out["status"]="PREDICTION_OR_ELIGIBILITY_UNAVAILABLE"
        return out
    stream=draws(h,6)
    for r in prediction["roots"]:
        root=r["root"]
        report=dict(root=root,arms=[])
        try:
            control=Growth(root);control.grow(stream,3)
            initial=np.asarray(control.edges,dtype="<i4")
            assert digest(initial.tobytes())==r["choice"]["edges_sha256"]
            control.grow(stream,5)
            assert digest(np.asarray(control.edges,dtype="<i4").tobytes())==r["prediction"]["control5_sha256"]
            assert digest(bytes(control.births))==r["prediction"]["births5_sha256"]
            assert digest(stream.slots[:len(control.births)].astype("<i4").tobytes())==r["prediction"]["slots5_sha256"]
            control.grow(stream,6)
            for predicted in r["prediction"]["arms"]:
                band=predicted["arm"]
                arm=dict(arm=band,levels=[])
                try:
                    net=Growth(root);net.grow(stream,3)
                    raw=switched(initial,edits_for(r["choice"],band))
                    assert digest(raw.tobytes())==predicted["edges3_sha256"]
                    edited=raw.copy()
                    net.edges=[tuple(e) for e in raw.tolist()]
                    net.reindex(len(net.incident))
                    for g in (5,6):
                        net.grow(stream,g,control.births)
                        raw=np.asarray(net.edges,dtype="<i4")
                        result=gap_check(int(raw.max())+1,raw)
                        result.update(g=g,edges_sha256=digest(raw.tobytes()))
                        if result["status"]=="NUMERICALLY_RESOLVED":
                            count=(6**g-1)//5
                            slots=stream.slots[:count]
                            births=np.asarray(control.births[:count])
                            low,lp=reducer.count(slots,births,43,edited,result["gap"]*(1-1e-4))
                            high,hp=reducer.count(slots,births,43,edited,result["gap"]*(1+1e-4))
                            result.update(inertia_lower=low,inertia_upper=high,min_pivot=min(lp,hp))
                            if low!=1 or high is None or high<2:
                                result["status"]="WITHHELD_INERTIA"
                        arm["levels"].append(result)
                except Exception as exc:
                    arm.update(kind=type(exc).__name__,error=str(exc))
                report["arms"].append(arm)
        except Exception as exc:
            report.update(kind=type(exc).__name__,error=str(exc))
        out["roots"].append(report)
    out["status"]="MEASURED_OR_RETAINED_FAILURES"
    return out


def targets(directory):
    index=json.loads((directory/"prediction-index.json").read_text())
    assert index["namespace"]==NAMESPACE and index["attempts"]==ATTEMPTS
    assert len(index["histories"])==ATTEMPTS
    frozen=directory/"PREDICTIONS.sha256"
    assert frozen.read_text().split()[0]==digest((directory/"prediction-index.json").read_bytes())
    # No production output path is used by the independent solver import.
    with tempfile.TemporaryDirectory() as temp:
        os.environ["MGREL_N01_OUTPUT"]=temp
        sys.path.insert(0,str(HERE.parent/"next-decision-N"))
        from admissibility import gap_check
        reducer=BlockReducer(Q/"elimination.cpp",temp)
        for item in index["histories"]:
            h=item["h"]
            src=directory/"predictions"/f"h{h:02d}.json"
            assert digest(src.read_bytes())==item["sha256"]
            path=directory/"targets"/f"h{h:02d}.json"
            if path.exists():
                existing=json.loads(path.read_text())
                assert existing["h"]==h and existing["prediction_sha256"]==item["sha256"]
            else:
                result=target_history(json.loads(src.read_text()),gap_check,reducer)
                result["prediction_sha256"]=item["sha256"]
                atomic(path,result)
            print("target",h,flush=True)


def report(directory):
    pairs=[]
    eligible=0
    eligibility_technical=[]
    failures=[]
    bracket_rows=[]
    reference_rows=[]
    for h in range(1,ATTEMPTS+1):
        p=json.loads((directory/"predictions"/f"h{h:02d}.json").read_text())
        t=json.loads((directory/"targets"/f"h{h:02d}.json").read_text())
        if not p["eligible"]:
            if any(r["status"]=="TECHNICAL" for r in p["roots"]):
                eligibility_technical.append(h)
            continue
        eligible+=1
        if any(r["status"]!="SELECTED" for r in p["roots"]):
            failures.append(h)
            continue
        rows={}
        complete=True
        for proot,troot in zip(p["roots"],t["roots"]):
            assert proot["root"]==troot["root"]
            if len(troot["arms"])!=3:
                complete=False
                continue
            for predicted,target in zip(proot["prediction"]["arms"],troot["arms"]):
                assert predicted["arm"]==target["arm"]
                if len(target["levels"])!=2 or any(level["status"]!="NUMERICALLY_RESOLVED" for level in target["levels"]):
                    complete=False
                    continue
                actual={f"gap{r['g']}":r["gap"] for r in target["levels"]}
                reference_rows.extend(target["levels"])
                rows[proot["root"],predicted["arm"]]={**predicted,**actual}
                bracket_rows.append(dict(h=h,root=proot["root"],arm=predicted["arm"],
                                         width=predicted["relative_width"],
                                         covered=bool(predicted["lower"]<=actual["gap5"]<=predicted["upper"])))
        if not complete or len(rows)!=6:
            failures.append(h)
            continue
        pairs.append((h,rows))
    scores={}
    for high,low in (("middle","short"),("far","middle"),("far","short")):
        methods=("gap6","gap3","multiple5","harmonic5","quadratic5","gap5")
        x=[]
        for h,rows in pairs:
            x.append([[np.log(rows[root,high][k]/rows[root,low][k]) for k in methods] for root in (0,1)])
        if not x:
            continue
        data=np.asarray(x)
        data=data.mean(axis=1)
        actual=data[:,0]
        n=len(actual)
        rng=np.random.default_rng(20261221)
        support=rng.integers(n,size=(20000,n))
        loss=(data[:,1:]-actual[:,None])**2
        estimates={}
        for i,k in enumerate(methods[1:]):
            diffs={}
            for b in ("gap3","multiple5","gap5"):
                d=loss[:,i]-loss[:,methods.index(b)-1]
                diffs[b]=dict(delta_mse=float(d.mean()),ci95=np.quantile(d[support].mean(axis=1),[.025,.975]).tolist())
            estimates[k]=dict(rmse=float(np.sqrt(loss[:,i].mean())),
                              adverse_detected=int(np.sum((data[:,i+1]<-1e-12)&(actual<-1e-12))),
                              false_alarms=int(np.sum((data[:,i+1]<-1e-12)&(actual>=-1e-12))),
                              ties=int(np.sum(abs(data[:,i+1])<=1e-12)),deltas=diffs)
        scores[high+"/"+low]=dict(histories=n,actual_negative=int(np.sum(actual<-1e-12)),
                                    methods=estimates,adverse=[dict(h=pairs[j][0],**dict(zip(methods,data[j].tolist())))
                                                               for j in np.flatnonzero(actual<-1e-12)])
    ci=binomtest(eligible,ATTEMPTS).proportion_ci(method="exact")
    atomic(directory/"report.json",dict(namespace=NAMESPACE,attempted=ATTEMPTS,eligible=eligible,
               eligibility_interval95=[ci.low,ci.high],eligibility_technical=eligibility_technical,
               complete=len(pairs),eligible_missing=failures,brackets=bracket_rows,contrasts=scores,
               reference_checks=len(reference_rows),
               max_solver_disagreement=max((r["max_gap_rel_error"] for r in reference_rows),default=None),
               max_residual=max((r["max_residual"] for r in reference_rows),default=None)))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=("prepare","targets","report"))
    parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args()
    globals()[args.stage](args.out)


if __name__=="__main__":
    main()
