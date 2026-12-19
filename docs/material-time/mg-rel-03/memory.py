"""MG-REL-03 A3 fixed memory-strength sensitivity with exact block matches."""
from concurrent.futures import ProcessPoolExecutor,as_completed
from collections import Counter
import argparse
import json
import time

import numpy as np
import run
import trap_audit

HERE=run.HERE
DATA=HERE/"memory-data"
QS=(0,25,50,75,90)
HISTORIES=range(111,117)
P=75
FAMILY=6


def configure(q):
    run.model_number=lambda family,p: 6000+q
    run.core.rng=lambda model,rep,stream:run.seed(FAMILY,rep,stream,model)


def growth(q,rep,branch,sequence=None):
    e_rng=run.seed(FAMILY,rep,0)
    d_rng=run.seed(FAMILY,rep,1)
    q_rng=run.seed(FAMILY,rep,2)
    edges=[(0,1)]
    tags=[bool(d_rng.random()<P/100)] if branch=="lineage" else []
    events=[]
    n=2
    for target in run.TARGETS:
        while n<target:
            idx=int(e_rng.integers(len(edges)))
            edge=edges[idx]
            edges[idx]=edges[-1];edges.pop()
            if branch=="lineage":
                previous=tags[idx]
                tags[idx]=tags[-1];tags.pop()
                fresh=bool(d_rng.random()<P/100)
                diamond=previous if q_rng.random()<q/100 else fresh
            else:
                diamond=bool(sequence[len(events)])
            patch,n=run.insert(edge,run.GADGETS["D" if diamond else "T"][0],n)
            edges.extend(patch)
            if branch=="lineage":tags.extend([diamond]*len(patch))
            events.append(diamond)
        yield n,edges.copy(),np.asarray(events,dtype=bool)


def shuffle(events,rep):
    out=events.copy()
    generator=run.seed(FAMILY,rep,3)
    start=0
    for target in run.TARGETS:
        end=(target-2)//4
        out[start:end]=generator.permutation(out[start:end])
        assert out[start:end].sum()==events[start:end].sum()
        start=end
    return out


def history(q,rep):
    configure(q)
    start=time.monotonic()
    prior=None
    for branch in ("lineage","shuffle"):
        folder=DATA/f"q{q:03d}-h{rep}-{branch}"
        seq=shuffle(prior,rep) if branch=="shuffle" else None
        for g,(n,edges,events) in zip(run.GENERATIONS,growth(q,rep,branch,seq)):
            old_deg=np.bincount(np.asarray(edges).ravel(),minlength=n)
            mutation=run.core.Perturbation(edges,n,run.seed(FAMILY,rep,10+g,q))
            for fraction in (0.,.02,.10):
                info=mutation.advance(fraction)
                if fraction==.02:
                    intermediate=info
                    continue
                tag="base" if fraction==0 else "10"
                path=folder/f"g{g}-{tag}.json"
                if not path.exists():
                    row=dict(family=FAMILY,p=P,q=q,history=rep,branch=branch,generation=g,
                             fraction=fraction,perturbation=info,D_count=int(events.sum()),
                             total_substitutions=len(events),realized_p=float(events.mean()))
                    if fraction:row["intermediate_2_percent"]=intermediate
                    if info["reached"]:
                        row.update(run.cheap(mutation.edges,n,P,rep,FAMILY,g))
                        assert np.array_equal(old_deg,np.bincount(np.asarray(mutation.edges).ravel(),minlength=n))
                        run.atomic_edges(path.with_suffix(".npz"),mutation.edges,n)
                        row["snapshot_sha256"]=run.hash_file(path.with_suffix(".npz"))
                        row["status"]="COMPUTED"
                    else:
                        row["status"]="BLOCKED"
                    run.atomic_json(path,row)
                if g==6 and not path.with_name(path.stem+"-trap.json").exists():
                    if json.loads(path.read_text())["status"]=="COMPUTED":
                        result=trap_audit.audit(path)
                        result["q"]=q
                        run.atomic_json(path.with_name(path.stem+"-trap.json"),result)
            if seq is not None:assert events.sum()==prior[:len(events)].sum()
        if branch=="lineage":prior=events
        np.save(folder/"gadget-sequence.npy",events)
    return dict(q=q,history=rep,seconds=time.monotonic()-start)


def interval(values,code):
    if not values:return None
    d=np.asarray(values,dtype=float)
    rng=run.seed(7,0,code)
    lo,hi=np.quantile(d[rng.integers(0,len(d),size=(10000,len(d)))].mean(axis=1),[.025,.975])
    return dict(n=len(d),mean=float(d.mean()),min=float(d.min()),max=float(d.max()),ci95=[float(lo),float(hi)])


def summarize():
    rows=list(DATA.rglob("g*-base.json"))+list(DATA.rglob("g*-10.json"))
    out=[]
    for q in QS:
        sizes=[]
        for g in run.GENERATIONS:
            for tag in ("base","10"):
                paired=[]
                for rep in HISTORIES:
                    a,b=(DATA/f"q{q:03d}-h{rep}-{branch}"/f"g{g}-{tag}.json" for branch in ("lineage","shuffle"))
                    if not a.exists() or not b.exists():continue
                    x,y=(json.loads(p.read_text()) for p in (a,b))
                    if x["status"]!="COMPUTED" or y["status"]!="COMPUTED":continue
                    assert x["D_count"]==y["D_count"]
                    item=dict(history=rep,realized_p=x["realized_p"],F64=y["bridges"]["F64"]-x["bridges"]["F64"],
                              F64_lineage=x["bridges"]["F64"],F64_shuffle=y["bridges"]["F64"],
                              distance_difference=x["geometry"]["mean_distance"]-y["geometry"]["mean_distance"])
                    if g==6:
                        ax,bx=(path.with_name(path.stem+"-trap.json") for path in (a,b))
                        if ax.exists() and bx.exists():
                            a2,b2=(json.loads(path.read_text()) for path in (ax,bx))
                            item["multi_scale"]={r:b2["F"][r]-value for r,value in a2["F"].items()}
                    paired.append(item)
                summary=dict(generation=g,tag=tag,paired=paired)
                for key in ("realized_p","F64","F64_lineage","F64_shuffle","distance_difference"):
                    summary[key]=interval([v[key] for v in paired],q*100+g*10+(tag=="10"))
                if g==6 and all("multi_scale" in v for v in paired) and paired:
                    summary["multi_scale"]={r:interval([v["multi_scale"][r] for v in paired],q*100+int(r)+(tag=="10")) for r in paired[0]["multi_scale"]}
                sizes.append(summary)
        out.append(dict(q=q,sizes=sizes))
    result=dict(rows=len(rows),expected_rows=480,grid=out,protocol_sha256=run.hash_file(HERE/"ADDENDUM-02.md"),
                code_sha256=run.hash_file(HERE/"memory.py"),
                prior_code_sha256=run.hash_file(HERE/"run.py"),
                audit_code_sha256=run.hash_file(HERE/"trap_audit.py"))
    run.atomic_json(HERE/"memory-results.json",result)
    print("Memory rows",len(rows),"/480")
    for item in out:
        print("q",item["q"],"g6 F64 benefit",item["sizes"][-2]["F64"],item["sizes"][-1]["F64"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=[1,2,3],default=3)
    parser.add_argument("--budget",type=float,default=300)
    opts=parser.parse_args()
    start=time.monotonic()
    pending=iter([(q,r) for q in QS for r in HISTORIES])
    with ProcessPoolExecutor(max_workers=opts.workers) as pool:
        active={}
        for _ in range(opts.workers):
            task=next(pending,None)
            if task:active[pool.submit(history,*task)]=task
        while active:
            future=next(as_completed(active)); task=active.pop(future)
            try:
                print(json.dumps(future.result()),flush=True)
            except Exception as exc:
                print(json.dumps(dict(task=task,error=repr(exc))),flush=True)
                run.atomic_json(HERE/f"memory-failure-{time.time_ns()}.json",
                                dict(task=task,error=repr(exc)))
            if time.monotonic()-start<opts.budget:
                task=next(pending,None)
                if task:active[pool.submit(history,*task)]=task
    summarize()


if __name__=="__main__":
    main()
