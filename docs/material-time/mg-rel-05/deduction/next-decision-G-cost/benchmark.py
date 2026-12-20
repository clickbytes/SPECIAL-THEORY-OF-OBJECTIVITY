"""Same-snapshot coarse and full sparse timing; deterministic bracket abstention coverage."""
import csv
import json
from pathlib import Path
import resource
import sys
import tempfile
import time

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
FRESH=HERE.parent/"next-decision-G-fresh"
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import (digest,switched,Growth,reduce_modules,assemble,gap,quadratic_gap)
sys.path.insert(0,str(HERE.parent/"next-decision-G-pole"))
from pole import certified_pole,bracket,BlockReducer,Q
sys.path.insert(0,str(FRESH))
from fresh import draws,edits_for
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import incidence,full_shift,gap_check


def elapsed(start):
    return time.perf_counter()-start


def benchmark():
    records=[]
    common=[]
    with tempfile.TemporaryDirectory() as temp:
        reducer=BlockReducer(Q/"elimination.cpp",temp)
        for h in (1,8,16):
            p=json.loads((FRESH/"predictions"/f"h{h:02d}.json").read_text())
            t=json.loads((FRESH/"targets"/f"h{h:02d}.json").read_text())
            for pr,tr in zip(p["roots"],t["roots"]):
                root=pr["root"]
                stream=draws(h,6)
                control=Growth(root);control.grow(stream,3)
                original=np.asarray(control.edges,dtype="<i4")
                arms={band:switched(original,edits_for(pr["choice"],band)) for band in ("short","middle","far")}
                owner=list(range(216))
                elapsed_control=0.
                for g in (5,6):
                    count=(6**g-1)//5
                    started=time.perf_counter()
                    while len(control.births)<count:
                        i=len(control.births)
                        slot=int(stream.slots[i])
                        label=owner[slot]
                        owner[slot]=owner[-1]
                        owner.pop()
                        owner.extend([-1]*6)
                        control.step(stream)
                        owner[-1 if control.births[-1] else -5]=label
                    untouched=np.asarray(control.edges,dtype="<i4")
                    labels=np.asarray(owner)
                    positions=np.flatnonzero(labels>=0)
                    assert np.array_equal(np.sort(labels[positions]),np.arange(216))
                    elapsed_control+=elapsed(started)
                    slots=stream.slots[:count]
                    births=np.asarray(control.births)
                    started=time.perf_counter()
                    modules=reduce_modules(slots,births)
                    reduce_time=elapsed(started)
                    started=time.perf_counter()
                    pole=certified_pole(untouched,174)
                    pole_time=elapsed(started)
                    common.append(dict(h=h,root=root,g=g,control_seconds=elapsed_control,
                                       reusable_reduction_seconds=reduce_time,pole_seconds=pole_time))
                    for target in tr["arms"]:
                        band=target["arm"]
                        old=arms[band]
                        known=next(r for r in target["levels"] if r["g"]==g)
                        started=time.perf_counter()
                        K,H,J=assemble(old,modules,174)
                        harmonic,_,_=gap(K,H)
                        harmonic_time=elapsed(started)
                        started=time.perf_counter()
                        quadratic=quadratic_gap(K,H,J,harmonic)
                        quadratic_time=elapsed(started)
                        started=time.perf_counter()
                        limits=bracket(K,H,J,pole["pole_bound"],harmonic,quadratic)
                        lower,lp=reducer.count(slots,births,43,old,limits["lower"])
                        upper,up=reducer.count(slots,births,43,old,limits["upper"])
                        bracket_time=elapsed(started)
                        started=time.perf_counter()
                        raw=untouched.copy()
                        raw[positions,1]=old[labels[positions],1]
                        assert digest(raw.tobytes())==known["edges_sha256"]
                        graph_time=elapsed(started)
                        started=time.perf_counter()
                        lap,d,norm,null=incidence(int(raw.max())+1,raw)
                        values,vectors=full_shift(norm,-1e-6,14,8)
                        single=float(values[1])
                        single_time=elapsed(started)
                        assert abs(single/known["gap"]-1)<1e-7
                        started=time.perf_counter()
                        exact=gap_check(int(raw.max())+1,raw)
                        low,pp=reducer.count(slots,births,43,old,exact["gap"]*(1-1e-4))
                        high,ph=reducer.count(slots,births,43,old,exact["gap"]*(1+1e-4))
                        full_time=elapsed(started)
                        assert exact["status"]=="NUMERICALLY_RESOLVED" and low==1 and high is not None and high>=2
                        assert abs(exact["gap"]/known["gap"]-1)<1e-7
                        admitted=lower==1 and upper is not None and upper>=2 and limits["lower"]<=exact["gap"]<=limits["upper"]
                        records.append(dict(h=h,root=root,g=g,arm=band,graph_sha256=known["edges_sha256"],
                                            harmonic_seconds=harmonic_time,quadratic_seconds=quadratic_time,bracket_seconds=bracket_time,
                                            exact_graph_seconds=graph_time,single_shift_seconds=single_time,full_reference_seconds=full_time,
                                            harmonic=harmonic,quadratic=quadratic,reference=exact["gap"],**limits,admitted=bool(admitted)))
                    print("benchmark",h,root,g,flush=True)
    return common,records


def rule_summary(rows,key):
    indexed={}
    gaps=0
    ratios=0
    signs=0
    count=0
    for row in rows:
        L,U=row["lower"],row["upper"]
        ok=row["admitted"]
        gaps+=ok and U/L<=1.05**2
        indexed.setdefault(key(row),{})[row["arm"]]=row
    for group in indexed.values():
        comparisons=(("middle","short"),("far","middle"),("far","short")) if "short" in group else (("high","low"),)
        for high,low in comparisons:
            a,b=group[high],group[low]
            L=a["lower"]/b["upper"]
            U=a["upper"]/b["lower"]
            ok=a["admitted"] and b["admitted"]
            ratios+=ok and U/L<=1.05**2
            signs+=ok and (L>1 or U<1)
            count+=1
    return dict(gaps_within_5_percent=int(gaps),gaps=len(rows),
                ratios_within_5_percent=int(ratios),ratios=count,definite_signs=int(signs))


def rules():
    archive=[]
    for r in csv.DictReader((HERE.parent/"next-decision-G-pole/brackets.csv").open()):
        archive.append(dict(cohort=r["cohort"],h=int(r["history"]),root=int(r["root"]),arm=r["arm"],
                            lower=float(r["lower"]),upper=float(r["upper"]),admitted=r["admitted"]=="True"))
    fresh=[]
    with tempfile.TemporaryDirectory() as temp:
        reducer=BlockReducer(Q/"elimination.cpp",temp)
        for h in range(1,17):
            pred=json.loads((FRESH/"predictions"/f"h{h:02d}.json").read_text())
            target=json.loads((FRESH/"targets"/f"h{h:02d}.json").read_text())
            stream=draws(h,5)
            for pr,tr in zip(pred["roots"],target["roots"]):
                control=Growth(pr["root"]);control.grow(stream,3)
                original=np.asarray(control.edges,dtype="<i4")
                assert digest(original.tobytes())==pr["choice"]["edges_sha256"]
                control.grow(stream,5)
                assert digest(np.asarray(control.edges,dtype="<i4").tobytes())==pr["prediction"]["control5_sha256"]
                births=np.asarray(control.births)
                for a,b in zip(pr["prediction"]["arms"],tr["arms"]):
                    exact=b["levels"][0]["gap"]
                    old=switched(original,edits_for(pr["choice"],a["arm"]))
                    lo,_=reducer.count(stream.slots,births,43,old,a["lower"])
                    hi,_=reducer.count(stream.slots,births,43,old,a["upper"])
                    fresh.append(dict(h=h,root=pr["root"],arm=a["arm"],lower=a["lower"],upper=a["upper"],
                                      count_lower=lo,count_upper=hi,
                                      admitted=a["lower"]<=exact<=a["upper"] and lo==1 and hi is not None and hi>=2))
    return dict(archive=rule_summary(archive,lambda r:(r["cohort"],r["h"],r["root"])),
                fresh=rule_summary(fresh,lambda r:(r["h"],r["root"])),
                fresh_endpoint_checks=fresh)


def summarize(common,records):
    result={}
    for g in (5,6):
        c=[r for r in common if r["g"]==g]
        rows=[r for r in records if r["g"]==g]
        setup=sum(r["reusable_reduction_seconds"]+r["pole_seconds"] for r in c)
        coarse=sum(r["harmonic_seconds"]+r["quadratic_seconds"]+r["bracket_seconds"] for r in rows)
        single=sum(r["exact_graph_seconds"]+r["single_shift_seconds"] for r in rows)
        exact=sum(r["exact_graph_seconds"]+r["full_reference_seconds"] for r in rows)
        delta=(exact-coarse)/len(rows)
        result[str(g)]=dict(root_blocks=len(c),arms=len(rows),shared_control_growth=sum(r["control_seconds"] for r in c),
                           setup=setup,coarse_per_arm=coarse/len(rows),coarse_total=setup+coarse,
                           single_shift_per_arm=single/len(rows),single_shift_total=single,
                           full_reference_per_arm=exact/len(rows),full_reference_total=exact,
                           break_even_arms_vs_full=((setup/len(c))/delta if delta>0 else None),
                           admitted_brackets=sum(r["admitted"] for r in rows),
                           same_size_rule=rule_summary(rows,lambda r:(r["h"],r["root"])))
    return result


if __name__=="__main__":
    common,records=benchmark()
    result=dict(common=common,records=records,summary=summarize(common,records),abstention=rules(),
                max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    (HERE/"benchmark.json").write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+"\n")
