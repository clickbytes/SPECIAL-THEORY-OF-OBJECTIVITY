"""Larger-window depth, preserving absent and unverified diagnostics."""
import json
from collections import Counter
import extend
import run
import numpy as np
import depth_extension as depth

HERE=run.HERE


def path_for(task):
    rep,g,b,k,kind=task
    p=0 if b=="iid" else 75
    return extend.DATA/run.label(5,p,rep,b)/f"g{g}-{k}-{kind}.json"


def get(rep,g,branch,tag,kind):
    path=path_for((rep,g,branch,tag,kind))
    return json.loads(path.read_text()) if path.exists() else None


def gate(rep,branch):
    cheap=extend.gate(5,75,rep,branch)
    if cheap["status"]!="PASS": return dict(status=cheap["status"],cheap=cheap)
    rows=run.get_rows(5,75,rep,branch)
    checks=[]
    details=[]
    for g in (6,7):
        spec=[get(rep,g,branch,k,"spectrum") for k in ("base","10","random")]
        t_spec=get(rep,g,"iid","base","spectrum")
        modes=[get(rep,g,branch,k,"modes") for k in ("base","10")]
        t_mode=get(rep,g,"iid","base","modes")
        t_path=extend.DATA/run.label(5,0,rep,"iid")/f"g{g}-base.json"
        t_basic=json.loads(t_path.read_text()) if t_path.exists() else None
        row=dict(g=g,checks={},plateaux={},PR={},trap_share={})
        for name,value in zip(("base","10","random","T"),spec+[t_spec]):
            row["plateaux"][name]=value["spectrum"]["plateau"] if value and value["status"]=="COMPUTED" else None
        a,b,c=(row["plateaux"][key] for key in ("base","10","random"))
        row["checks"]["plateau_minimum"]=None if a is None or b is None else a["octaves"]>=2 and b["octaves"]>=2
        row["checks"]["random_distinction"]=None if c is None else c["octaves"]<2
        row["checks"]["T_spectrum_available"]=None if row["plateaux"]["T"] is None else True
        changes=[run.relative(a[x],b[x]) for x in ("octaves","median")] if a is not None and b is not None else [None,None]
        row["checks"]["spectral_change"]=False if any(x is not None and x>.20 for x in changes) else (None if any(x is None for x in changes) else True)
        row["spectral_relative_changes"]=changes
        mode_ok=[]
        for name,value in zip(("base","10","T"),modes+[t_mode]):
            for rank in ("8","16"):
                m=value.get("modes",{}).get(rank) if value and value["status"]=="COMPUTED" else None
                mode_ok.append(m is not None and m.get("status")=="COMPUTED")
                if rank=="16":
                    row["PR"][name]=m["PR"] if m and m.get("status")=="COMPUTED" else None
                    row["trap_share"][name]=m["trap_share"]["64"] if m and m.get("status")=="COMPUTED" else None
        row["checks"]["projector"]=True if all(mode_ok) else None
        shares=row["trap_share"]
        row["checks"]["trap_share"]=None if any(v is None for v in shares.values()) else shares["base"]<shares["T"] and shares["10"]<shares["T"]
        row["checks"]["trap_fraction"]=None if t_basic is None else all(rows[g,k]["bridges"]["F64"]<t_basic["bridges"]["F64"] for k in ("base","10"))
        checks.extend(row["checks"].values())
        details.append(row)
    status="FAIL" if False in checks else ("UNAVAILABLE" if None in checks else "PASS")
    return dict(status=status,cheap=cheap,details=details)


def main():
    extend.configure()
    tasks=depth.task_order()
    rows=[]
    for task in tasks:
        path=path_for(task)
        if path.exists():
            result=json.loads(path.read_text())
            state=result["status"]
            if task[-1]=="modes" and state=="COMPUTED":
                if any(result.get("modes",{}).get(r,{}).get("status")!="COMPUTED" for r in ("8","16")):
                    state="UNVERIFIED_MODES"
        else:
            state="PENDING"
            log=HERE/"a4-logs"/f"{task[0]}-g{task[1]}-{task[2]}-{task[3]}-{task[4]}.json"
            if log.exists():state=json.loads(log.read_text())["status"]
        rows.append(dict(task=task,state=state))
    gates={branch:[dict(history=rep,**gate(rep,branch)) for rep in depth.REPS] for branch in ("lineage","shuffle")}
    out=dict(addendum_sha256=run.hash_file(HERE/"ADDENDUM-03.md"),code_sha256=run.hash_file(HERE/"depth_extension.py"),
             tasks=rows,task_counts=dict(Counter(r["state"] for r in rows)),
             gates=gates,gate_counts={k:dict(Counter(x["status"] for x in v)) for k,v in gates.items()})
    descriptive=[]
    for g in (6,7):
        for tag in ("base","10"):
            pairs=[]
            for rep in depth.REPS:
                x,y=(get(rep,g,b,tag,"modes") for b in ("lineage","shuffle"))
                if not x or not y:continue
                a,b=(d.get("modes",{}).get("16",{}) for d in (x,y))
                if a.get("status")!="COMPUTED" or b.get("status")!="COMPUTED":continue
                pairs.append(dict(history=rep,PR_lineage=a["PR"],PR_shuffle=b["PR"],
                                  share_lineage=a["trap_share"]["64"],share_shuffle=b["trap_share"]["64"]))
            row=dict(generation=g,tag=tag,pairs=pairs)
            if pairs:
                for field in ("PR_lineage","PR_shuffle","share_lineage","share_shuffle"):
                    row[field]=float(np.mean([x[field] for x in pairs]))
                for name,values in (("PR_benefit",[x["PR_lineage"]-x["PR_shuffle"] for x in pairs]),
                                    ("trap_share_benefit",[x["share_shuffle"]-x["share_lineage"] for x in pairs])):
                    arr=np.asarray(values)
                    rng=run.seed(8,0,g*10+(tag=="10"))
                    row[name]=dict(n=len(arr),mean=float(arr.mean()),ci95=(np.quantile(arr[rng.integers(0,len(arr),size=(10000,len(arr)))].mean(axis=1),[.025,.975]).tolist() if len(arr)>1 else None))
            descriptive.append(row)
    out["paired_rank16"]=descriptive
    run.atomic_json(HERE/"depth-extension-results.json",out)
    print(out["task_counts"],out["gate_counts"])
    for branch in gates:
        for rep in gates[branch]:
            print(branch,rep["history"],rep["status"],[(x["g"],x["plateaux"]) for x in rep.get("details",[])])


if __name__=="__main__":
    main()
