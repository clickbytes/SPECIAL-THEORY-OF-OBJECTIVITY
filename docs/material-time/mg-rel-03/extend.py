"""Fresh g7 diagnostic extension, frozen after original breadth stage."""
import argparse
import time
import json

import numpy as np
import run

HERE=run.HERE
DATA=HERE/"extension-data"
GENERATIONS=(3,4,5,6,7)
TARGETS=(174,1038,6222,37326,223950)
P_GRID=(0,75,90,95,100)


def configure():
    # The original runner is imported, not edited. This separate process
    # supplies the extension size list and disjoint seed/model namespace.
    run.TARGETS=TARGETS
    run.GENERATIONS=GENERATIONS
    run.DATA=DATA
    run.model_number=lambda family,p: 1000*family+p
    run.core.rng=lambda model,rep,stream: run.seed(model//1000,rep,stream,model)


def shuffle(events,rep):
    out=events.copy()
    start=0
    generator=run.seed(5,rep,3)
    for n in TARGETS:
        end=(n-2)//4
        out[start:end]=generator.permutation(out[start:end])
        assert out[start:end].sum()==events[start:end].sum()
        start=end
    return out


def history(p,rep,family):
    configure()
    start=time.monotonic()
    branches=("iid",) if family==4 else ("lineage","shuffle")
    prior=None
    for branch in branches:
        name=run.label(family,p,rep,branch)
        seq=shuffle(prior,rep) if branch=="shuffle" else None
        for g,(n,edges,events) in zip(GENERATIONS,run.growth(p,rep,family,branch,seq)):
            old_deg=np.bincount(np.asarray(edges).ravel(),minlength=n)
            mutation=run.core.Perturbation(edges,n,run.seed(family,rep,10+g,p))
            for fraction in (0.,.02,.10):
                info=mutation.advance(fraction)
                if fraction==.02:
                    intermediate=info
                    continue
                tag="base" if fraction==0 else "10"
                path=DATA/name/f"g{g}-{tag}.json"
                if path.exists():continue
                row=dict(family=family,p=p,history=rep,branch=branch,generation=g,
                         fraction=fraction,perturbation=info,D_count=int(events.sum()),
                         total_substitutions=len(events),realized_p=float(events.mean()))
                if fraction:row["intermediate_2_percent"]=intermediate
                if info["reached"]:
                    row.update(run.cheap(mutation.edges,n,p,rep,family,g))
                    assert np.array_equal(old_deg,np.bincount(np.asarray(mutation.edges).ravel(),minlength=n))
                    run.atomic_edges(path.with_suffix(".npz"),mutation.edges,n)
                    row["snapshot_sha256"]=run.hash_file(path.with_suffix(".npz"))
                    row["status"]="COMPUTED"
                else:
                    row["status"]="BLOCKED"
                run.atomic_json(path,row)
            if seq is not None:
                assert events.sum()==prior[:len(events)].sum()
        if branch=="lineage":
            prior=events
        if branch!="iid":
            np.save(DATA/name/"gadget-sequence.npy",events)
    return dict(p=p,history=rep,family=family,seconds=time.monotonic()-start)


def gate(family,p,rep,branch):
    configure()
    rows=run.get_rows(family,p,rep,branch)
    if len(rows)!=10 or any(r["status"]!="COMPUTED" for r in rows.values()):
        return dict(status="UNAVAILABLE",reason="missing or blocked extension row")
    a,b=(run.fit([rows[g,k] for g in (4,5,6,7)]) for k in ("base","10"))
    checks=[a["alpha"]>0,b["alpha"]>0,a["power_relative_error"]<a["logarithmic_relative_error"],
            b["power_relative_error"]<b["logarithmic_relative_error"]]
    changes=[run.relative(a["alpha"],b["alpha"])]
    missing=False
    for g in (6,7):
        x,y=rows[g,"base"],rows[g,"10"]
        changes.append(run.relative(x["geometry"]["mean_distance"],y["geometry"]["mean_distance"]))
        for key in ("dh","dw"):
            ax,ay=run.exponent(x,key),run.exponent(y,key)
            if ax is None or ay is None:missing=True
            elif key=="dh":checks.extend([ax>0,ay>0])
            changes.append(run.relative(ax,ay))
    if not all(checks) or any(c is not None and c>.20 for c in changes):status="FAIL"
    elif missing or not run.valid_changes(changes):status="UNAVAILABLE"
    else:status="PASS"
    return dict(status=status,base_fit=a,perturbed_fit=b,relative_changes=changes,
                checks=checks,volume_fit_missing=missing)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=[1,2,3],default=3)
    parser.add_argument("--budget",type=float,default=540)
    opts=parser.parse_args()
    configure()
    # Interleave the fresh lineage pairs with the independent mixture grid.
    tasks=[(p,rep,4) for rep in range(91,97) for p in P_GRID]
    tasks=[(75,rep,5) for rep in range(101,107)]+tasks
    # Reuse the generic worker scheduler with the extension callable.
    start=time.monotonic()
    from concurrent.futures import ProcessPoolExecutor,as_completed
    pending=iter(tasks)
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
                run.atomic_json(HERE/f"extension-failure-{time.time_ns()}.json",
                                dict(task=task,error=repr(exc)))
            if time.monotonic()-start<opts.budget:
                task=next(pending,None)
                if task:active[pool.submit(history,*task)]=task
    print("Elapsed seconds:",time.monotonic()-start,flush=True)


if __name__=="__main__":
    main()
