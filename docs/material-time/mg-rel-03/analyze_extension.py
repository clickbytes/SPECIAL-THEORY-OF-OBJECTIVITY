"""Summarize the frozen larger-size diagnostic without modifying the original screen."""
import json
from collections import Counter
import extend
import run
from analyze import interval

HERE=run.HERE


def summarize_group(family,p,histories,branches):
    rows=[]
    for rep in histories:
        entry=dict(history=rep)
        for branch in branches:
            entry[branch]=extend.gate(family,p,rep,branch)
        rows.append(entry)
    sizes=[]
    for g in extend.GENERATIONS:
        for tag in ("base","10"):
            pair=dict(generation=g,tag=tag)
            for branch in branches:
                subset=[run.get_rows(family,p,rep,branch).get((g,tag)) for rep in histories]
                subset=[x for x in subset if x and x["status"]=="COMPUTED"]
                pair[branch]={"rows":len(subset),
                    "F64":interval([r["bridges"]["F64"] for r in subset],g+p*10+family),
                    "mean_distance":interval([r["geometry"]["mean_distance"] for r in subset],g+p*10+family),
                    "dH":interval([r["geometry"]["dh"]["exponent"] for r in subset if r["geometry"]["dh"]],g+p*10+family),
                    "dw":interval([r["geometry"]["dw"]["exponent"] for r in subset if r["geometry"]["dw"]],g+p*10+family)}
            if len(branches)==2:
                values=[]
                for rep in histories:
                    x=run.get_rows(family,p,rep,branches[0]).get((g,tag))
                    y=run.get_rows(family,p,rep,branches[1]).get((g,tag))
                    if x and y and x["status"]=="COMPUTED" and y["status"]=="COMPUTED":
                        assert x["D_count"]==y["D_count"]
                        values.append(y["bridges"]["F64"]-x["bridges"]["F64"])
                pair["paired_F64_benefit"]=interval(values,g+p*10+family+100)
            sizes.append(pair)
    return dict(p=p,family=family,histories=rows,sizes=sizes,
                gate_counts={b:dict(Counter(x[b]["status"] for x in rows)) for b in branches})


def main():
    extend.configure()
    independent=[summarize_group(4,p,range(91,97),["iid"]) for p in extend.P_GRID]
    pairs=summarize_group(5,75,range(101,107),["lineage","shuffle"])
    all_rows=list(extend.DATA.rglob("g*-base.json"))+list(extend.DATA.rglob("g*-10.json"))
    result=dict(addendum_sha256=run.hash_file(HERE/"ADDENDUM-01.md"),rows=len(all_rows),expected_rows=420,
                independent=independent,lineage=pairs,
                code_sha256=run.hash_file(HERE/"extend.py"),
                prior_code_sha256=run.hash_file(HERE/"run.py"),
                failures=[json.loads(p.read_text()) for p in HERE.glob("extension-failure-*.json")])
    run.atomic_json(HERE/"extension-results.json",result)
    print("Extension rows",len(all_rows),"/420")
    for p in independent:
        print("p",p["p"],p["gate_counts"],"g7 F64",p["sizes"][-2]["iid"]["F64"],p["sizes"][-1]["iid"]["F64"])
    print("Lineage",pairs["gate_counts"])
    for item in pairs["sizes"][-4:]:
        print(item["generation"],item["tag"],item["paired_F64_benefit"])


if __name__=="__main__":
    main()
