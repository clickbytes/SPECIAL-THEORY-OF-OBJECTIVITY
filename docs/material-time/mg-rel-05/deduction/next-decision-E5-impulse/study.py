"""Chronological A/B geometry probe development and fixed training transfer."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np

from growth import NS,RULES,KERNELS,HISTORIES,snapshots
from probes import measure,sha

HERE=Path(__file__).resolve().parent
OBS=("dH","ds","dw")


def atomic(path,data):
    text=json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if path.exists():assert path.read_text()==text
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(".tmp");tmp.write_text(text);tmp.replace(path)


def run_stage(stage,output):
    gmax=5 if stage=="train" else 6
    if stage=="holdout":
        assert (output/"training-models.json").exists() and (output/"TRAINING.sha256").exists()
        import hashlib
        assert (output/"TRAINING.sha256").read_text().split()[0]==hashlib.sha256((output/"training-models.json").read_bytes()).hexdigest()
        manifest=output/"TRAIN-ROWS.sha256"
        assert manifest.exists()
        for line in manifest.read_text().splitlines():
            expected,name=line.split(None,1)
            assert hashlib.sha256((output/name).read_bytes()).hexdigest()==expected
    for h in HISTORIES:
        for root in (0,1):
            for rule in RULES:
                for kernel in KERNELS:
                    name=f"h{h:02d}-r{root}-{rule}-{kernel}.json"
                    path=output/stage/name
                    if path.exists():continue
                    rows=[]
                    try:
                        old=None
                        if stage=="holdout":
                            old={r["g"]:r for r in json.loads((output/"train"/name).read_text())["rows"]}
                        for g,edges,share in snapshots(h,root,rule,kernel,gmax):
                            hash_edges=sha(edges)
                            if g<gmax and stage=="holdout":
                                assert old[g]["edges_sha256"]==hash_edges
                                continue
                            probe=measure(edges,int(edges.max())+1,[NS,h,20,root,g],[NS,h,21,root,g],
                                          NS+1000*h+100*root+g)
                            rows.append(dict(g=g,edges_sha256=hash_edges,active_D_share=share,probe=probe,status="COMPUTED"))
                        result=dict(h=h,root=root,rule=rule,kernel=kernel,stage=stage,rows=rows,status="COMPUTED")
                    except Exception as exc:
                        result=dict(h=h,root=root,rule=rule,kernel=kernel,stage=stage,rows=rows,status="TECHNICAL",
                                    error=str(exc),kind=type(exc).__name__)
                    atomic(path,result)
                    print(stage,h,root,rule,kernel,result["status"],flush=True)


def collect(output,stage):
    rows=[]
    paths=sorted((output/stage).glob("*.json"))
    assert len(paths)==len(HISTORIES)*2*len(RULES)*len(KERNELS)
    for path in paths:
        result=json.loads(path.read_text())
        for row in result["rows"]:
            rows.append(dict(h=result["h"],root=result["root"],rule=result["rule"],kernel=result["kernel"],**row))
    return rows


def coordinate(x,shape):
    if shape=="power":return np.log(x)
    if shape=="logarithmic":return np.log(np.log(x))
    return x


def design_points(rows,obs,shape,shared,beta):
    matrix=[];target=[];weights=[]
    for row in rows:
        rec=row["probe"]["uniform"][obs]
        mask=np.asarray(rec["mask"])
        x=np.asarray(rec["x"])[mask];y=np.asarray(rec["curve"])[mask]
        if len(x)<4 or rec["estimate"] is None:continue
        pos=RULES.index(row["rule"]);u=coordinate(x,shape)
        cols=2+(1 if shared else 2)+(2 if beta is not None else 0)
        X=np.zeros((len(x),cols))
        X[:,pos]=1;X[:,2+(0 if shared else pos)]=u
        if beta is not None:X[:,-2+pos]=u*row["probe"]["n"]**(-beta)
        matrix.append(X);target.append(np.log(y));weights.extend([1/len(x)]*len(x))
    return np.vstack(matrix),np.concatenate(target),np.asarray(weights)


def fit_models(output):
    rows=collect(output,"train")
    result={}
    for kernel in KERNELS:
        result[kernel]={}
        for obs in OBS:
            valid=[r for r in rows if r["kernel"]==kernel and r["probe"]["uniform"][obs]["estimate"] is not None]
            support={rule:dict(histories=sorted({r["h"] for r in valid if r["rule"]==rule}),
                               sizes=sorted({r["g"] for r in valid if r["rule"]==rule})) for rule in RULES}
            if any(len(s["histories"])!=len(HISTORIES) or len(s["sizes"])<2 for s in support.values()):
                result[kernel][obs]=dict(status="UNRESOLVED_TRAINING_SUPPORT",support=support)
                continue
            domain={rule:[float(min(x for r in valid if r["rule"]==rule for x,m in zip(r["probe"]["uniform"][obs]["x"],r["probe"]["uniform"][obs]["mask"]) if m)),
                          float(max(x for r in valid if r["rule"]==rule for x,m in zip(r["probe"]["uniform"][obs]["x"],r["probe"]["uniform"][obs]["mask"]) if m))] for rule in RULES}
            models=[]
            for shape in ("power","logarithmic","exponential"):
                for shared in (True,False):
                    options=[]
                    for beta in (None,.25,.5,1.):
                        X,y,w=design_points(valid,obs,shape,shared,beta)
                        coef,*_=np.linalg.lstsq(X*np.sqrt(w[:,None]),y*np.sqrt(w),rcond=None)
                        loss=float(np.sum(w*(X@coef-y)**2)/w.sum())
                        options.append(dict(shape=shape,shared=shared,beta=beta,coefficients=coef.tolist(),training_log_mse=loss,
                                            prefactors={rule:float(np.exp(coef[i])) for i,rule in enumerate(RULES)}))
                    models.append(min(options,key=lambda r:r["training_log_mse"]))
            result[kernel][obs]=dict(status="TRAINED",support=support,domain=domain,models=models)
    atomic(output/"training-models.json",result)


def grouped_nrmse(values,required):
    by={}
    for row in values:by.setdefault(row["h"],[]).append(row)
    blocks=[]
    for h in HISTORIES:
        rows=by.get(h,[])
        if len(rows)==required:
            blocks.append([sum(x["mse"] for x in rows),sum(x["rms"] for x in rows)])
    if not blocks:
        return dict(complete_histories=0,ci95=None)
    blocks=np.asarray(blocks)
    draw=np.random.default_rng(20261222).integers(len(blocks),size=(10000,len(blocks)))
    sums=blocks[draw].sum(axis=1)
    ci=np.quantile(np.sqrt(sums[:,0]/sums[:,1]),[.025,.975]).tolist()
    return dict(complete_histories=len(blocks),paired_nrmse=float(np.sqrt(blocks[:,0].sum()/blocks[:,1].sum())),ci95=ci)


def direct_curves(selected,obs,prefactors,domain):
    by={(r["h"],r["root"],r["rule"]):r for r in selected}
    values=[]
    for h in HISTORIES:
        for root in (0,1):
            if (h,root,"A") not in by or (h,root,"B") not in by:continue
            a=by[h,root,"A"]["probe"]["uniform"][obs]
            b=by[h,root,"B"]["probe"]["uniform"][obs]
            x=np.asarray(a["x"])
            assert a["x"]==b["x"]
            mask=np.asarray(a["mask"])&np.asarray(b["mask"])
            lo=max(domain["A"][0],domain["B"][0]);hi=min(domain["A"][1],domain["B"][1])
            mask &= (x>=lo)&(x<=hi)
            if mask.sum()<4:continue
            u=np.asarray(a["curve"])[mask]/prefactors["A"]
            v=np.asarray(b["curve"])[mask]/prefactors["B"]
            values.append(dict(h=h,root=root,points=int(mask.sum()),mse=float(np.mean((u-v)**2)),rms=float(np.mean(u*u))))
    return dict(rows=values,comparison=grouped_nrmse(values,2))


def relation_summary(rows,kernel,rule):
    index={(r["h"],r["root"]):r["probe"]["ds_minus_2dh_over_dw"] for r in rows if r["kernel"]==kernel and r["rule"]==rule}
    x=[np.mean([index[h,root] for root in (0,1)]) for h in HISTORIES if all(index.get((h,root)) is not None for root in (0,1))]
    if not x:return dict(histories=0,status="UNRESOLVED")
    draw=np.random.default_rng(20261222).integers(len(x),size=(10000,len(x)))
    return dict(histories=len(x),mean=float(np.mean(x)),ci95=np.quantile(np.asarray(x)[draw].mean(axis=1),[.025,.975]).tolist())


def evaluate(output):
    models=json.loads((output/"training-models.json").read_text())
    rows=collect(output,"holdout")
    result={}
    for kernel in KERNELS:
        result[kernel]={"dimension_relation":{rule:relation_summary(rows,kernel,rule) for rule in RULES}}
        for obs in OBS:
            train=models[kernel][obs]
            selected=[r for r in rows if r["kernel"]==kernel]
            estimates={}
            for r in selected:
                value=r["probe"]["uniform"][obs]["estimate"]
                if value is not None:estimates[r["h"],r["root"],r["rule"]]=value
            diffs=[]
            for h in HISTORIES:
                if all((h,root,rule) in estimates for root in (0,1) for rule in RULES):
                    diffs.append(float(np.mean([estimates[h,root,"B"]/estimates[h,root,"A"]-1 for root in (0,1)])))
            out=dict(valid_g6_estimates=len(estimates),complete_exponent_pairs=len(diffs))
            if diffs:
                draws=np.random.default_rng(20261222).integers(len(diffs),size=(10000,len(diffs)))
                out.update(mean_relative_B_minus_A=float(np.mean(diffs)),relative_difference_ci95=np.quantile(np.asarray(diffs)[draws].mean(axis=1),[.025,.975]).tolist())
            if train["status"]!="TRAINED":
                out.update(status=train["status"],support=train["support"])
                result[kernel][obs]=out
                continue
            scored=[]
            for model in train["models"]:
                values=[]
                for r in selected:
                    rec=r["probe"]["uniform"][obs];mask=np.asarray(rec["mask"]);x=np.asarray(rec["x"])
                    lo,hi=train["domain"][r["rule"]];mask &= (x>=lo)&(x<=hi)
                    if mask.sum()<4:continue
                    x=x[mask];y=np.asarray(rec["curve"])[mask]
                    coef=np.asarray(model["coefficients"]);pos=RULES.index(r["rule"]);u=coordinate(x,model["shape"])
                    z=coef[pos]+coef[2+(0 if model["shared"] else pos)]*u
                    if model["beta"] is not None:z=z+coef[-2+pos]*u*r["probe"]["n"]**(-model["beta"])
                    prediction=np.exp(z);amp=model["prefactors"][r["rule"]]
                    values.append(dict(h=r["h"],root=r["root"],rule=r["rule"],points=len(x),
                                       mse=float(np.mean(((prediction-y)/amp)**2)),rms=float(np.mean((y/amp)**2))))
                if values:
                    score=float(np.sqrt(sum(x["mse"] for x in values)/sum(x["rms"] for x in values)))
                else:score=None
                scored.append(dict(shape=model["shape"],shared=model["shared"],beta=model["beta"],
                                   holdout_nrmse=score,curves=len(values),expected=len(selected),rows=values,paired=grouped_nrmse(values,4)))
            shared_power=next(m for m in train["models"] if m["shape"]=="power" and m["shared"])
            out.update(status="COMPUTED_DESCRIPTIVE",models=scored,
                       direct_shared_power_normalized_curves=direct_curves(selected,obs,shared_power["prefactors"],train["domain"]))
            result[kernel][obs]=out
    atomic(output/"holdout-report.json",result)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=("train","fit","holdout","report"))
    parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args()
    if args.stage in ("train","holdout"):run_stage(args.stage,args.out)
    elif args.stage=="fit":fit_models(args.out)
    else:evaluate(args.out)
