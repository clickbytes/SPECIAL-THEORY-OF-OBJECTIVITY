"""Summarize every scheduled row; paired uncertainty over histories."""
from collections import Counter
import json
from pathlib import Path
import numpy as np
import run

HERE=Path(__file__).resolve().parent


def interval(values, stream):
    arr=np.array(values,dtype=float)
    if not len(arr):return None
    ids=run.seed(3,0,stream).integers(0,len(arr),size=(10000,len(arr)))
    lo,hi=np.quantile(arr[ids].mean(axis=1),[.025,.975])
    return dict(n=len(arr),mean=float(arr.mean()),min=float(arr.min()),max=float(arr.max()),
                ci95=[float(lo),float(hi)])


def primary():
    outcomes=[]
    for p in run.P_GRID:
        history=[]
        for rep in range(61,67):
            rows=run.get_rows(1,p,rep,"iid")
            a=run.cheap_gate(1,p,rep,"iid")
            history.append(dict(history=rep,cheap=a,full=run.full_gate(1,p,rep,"iid") if p else "T_CONTROL",
                                rows=len(rows)))
        sizes=[]
        for g in run.GENERATIONS:
            by_tag={}
            for k in ("base","10"):
                rows=[run.get_rows(1,p,r,"iid").get((g,k)) for r in range(61,67)]
                valid=[r for r in rows if r and r["status"]=="COMPUTED"]
                item=dict(count=len(valid))
                for field in ("dh","dw"):
                    vals=[r["geometry"][field]["exponent"] for r in valid if r["geometry"][field] is not None]
                    item[field]=interval(vals,p*100+g*10+(0 if k=="base" else 1))
                for key in ("F64","F16"):
                    item[key]=interval([r["bridges"][key] for r in valid],p*100+g*10+(0 if k=="base" else 1))
                item["mean_distance"]=interval([r["geometry"]["mean_distance"] for r in valid],p*100+g*10)
                by_tag[k]=item
            sizes.append(dict(generation=g,observations=by_tag))
        outcomes.append(dict(p=p, histories=history,sizes=sizes,
                             cheap_counts=dict(Counter(h["cheap"]["status"] for h in history)),
                             full_counts=dict(Counter(h["full"] for h in history))))
    return outcomes


def lineage():
    outcomes=[]
    for p in run.LINEAGE_GRID:
        paired=[]
        for rep in range(81,87):
            a=run.get_rows(2,p,rep,"lineage");b=run.get_rows(2,p,rep,"shuffle")
            values=[]
            for g in run.GENERATIONS:
                for k in ("base","10"):
                    x,y=a.get((g,k)),b.get((g,k))
                    if not x or not y or x["status"]!="COMPUTED" or y["status"]!="COMPUTED":continue
                    assert x["D_count"]==y["D_count"]
                    values.append(dict(generation=g,tag=k,D_count=x["D_count"],
                                       realized_p=x["realized_p"],
                                       F64_benefit=y["bridges"]["F64"]-x["bridges"]["F64"],
                                       F64_lineage=x["bridges"]["F64"],F64_shuffle=y["bridges"]["F64"],
                                       mean_distance_difference=x["geometry"]["mean_distance"]-y["geometry"]["mean_distance"]))
            paired.append(dict(history=rep,values=values,
                               lineage_cheap=run.cheap_gate(2,p,rep,"lineage"),
                               shuffle_cheap=run.cheap_gate(2,p,rep,"shuffle")))
        summaries=[]
        for g in run.GENERATIONS:
            for k in ("base","10"):
                vals=[x for h in paired for x in h["values"] if x["generation"]==g and x["tag"]==k]
                row=dict(generation=g,tag=k)
                for key in ("F64_benefit","F64_lineage","F64_shuffle","mean_distance_difference","realized_p"):
                    row[key]=interval([x[key] for x in vals],p*100+g*10+(0 if k=="base" else 1))
                summaries.append(row)
        outcomes.append(dict(p=p,paired=paired,summaries=summaries,
                             lineage_cheap_counts=dict(Counter(h["lineage_cheap"]["status"] for h in paired)),
                             shuffle_cheap_counts=dict(Counter(h["shuffle_cheap"]["status"] for h in paired))))
    return outcomes


def main():
    rows=list(run.DATA.rglob("g*-base.json"))+list(run.DATA.rglob("g*-10.json"))
    full=list(run.DATA.rglob("*-full.json"))
    primary_=primary();lineage_=lineage()
    tasks=run.primary_tasks(range(61,67))
    pending=[list(task) for task in tasks if not (run.DATA/run.label(*task[:4])/f"g{task[4]}-{task[5]}-full.json").exists()]
    result=dict(model_ids=["MG3-IID-DT","MG3-LINEAGE"],protocol_sha256=run.hash_file(HERE/"PROTOCOL.md"),
                code_sha256=run.hash_file(HERE/"run.py"),
                prior_code_sha256={str(x.relative_to(HERE.parent)):run.hash_file(x) for x in (run.OLD/"run.py",run.OLD/"analyze.py",HERE.parent/"relational_growth_grammar.py",HERE.parent/"grammar_spectral.py")},
                cheap_rows=len(rows),expected_cheap_rows=624,full_rows=len(full),expected_primary_depth=len(tasks),
                pending_primary_depth=pending,primary=primary_,lineage=lineage_,
                provisional_interior=[x["p"] for x in primary_[1:-1] if x["full_counts"].get("PASS",0)>=4],
                failures=[json.loads(p.read_text()) for p in HERE.glob("failure-*.json")])
    run.atomic_json(HERE/"results.json",result)
    print("Cheap rows",len(rows),"full rows",len(full),"pending depth",len(pending))
    for p in primary_:
        n=p["sizes"][-1]["observations"]
        print("p",p["p"],"cheap",p["cheap_counts"],"full",p["full_counts"],
              "F64 base/10",n["base"]["F64"]["mean"],n["10"]["F64"]["mean"])
    for p in lineage_:
        print("lineage",p["p"],p["summaries"][-2]["F64_benefit"],p["summaries"][-1]["F64_benefit"])


if __name__=="__main__":
    main()
