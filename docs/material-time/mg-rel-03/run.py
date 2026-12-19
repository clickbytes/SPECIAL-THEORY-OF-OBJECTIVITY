"""MG-REL-03 finite mixed grammar and matched-lineage diagnostics."""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.sparse import diags, eye

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "mg-next" / "MG2-01"
DATA = HERE / "data"
P_GRID = (0, 25, 50, 75, 90, 95, 100)
LINEAGE_GRID = (75, 90, 95)
GENERATIONS = (3, 4, 5, 6)
TARGETS = (174, 1038, 6222, 37326)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


core = load_module("mg2_geometry", OLD / "run.py")
fit = load_module("mg2_analysis", OLD / "analyze.py").scaling
from relational_growth_grammar import GADGETS, insert  # noqa: E402


def seed(family, history, stream, model=None):
    words = [20261221, family, history, stream]
    if model is not None:
        words.append(model)
    return np.random.default_rng(np.random.SeedSequence(words))


def measurement_rng(model, history, stream):
    return seed(1 if model < 300 else 2, history, stream, model)


core.rng = measurement_rng


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hash_edges(edges):
    sorted_edges = sorted(core.canonical(*e) for e in edges)
    return hashlib.sha256(np.asarray(sorted_edges, dtype="<i8").tobytes()).hexdigest()


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(core.gs.serial(value), separators=(",", ":"), allow_nan=False))
    tmp.replace(path)


def atomic_edges(path, edges, n):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("wb") as stream:
        np.savez_compressed(stream, edges=np.asarray(edges, dtype=np.int32), n=n)
    tmp.replace(path)


def model_number(family, p):
    return (100 if family == 1 else 300) + p


def label(family, p, rep, branch):
    return f"f{family}-p{p:03d}-h{rep}-{branch}"


def growth(p, rep, family, branch, sequence=None):
    """Fixed edge stream; either independent, inherited-label, or shuffled choices."""
    edge_rng = seed(family, rep, 0)
    gadget_rng = seed(family, rep, 1)
    memory_rng = seed(family, rep, 2)
    edges = [(0, 1)]
    tags = [bool(gadget_rng.random() < p / 100)] if branch == "lineage" else []
    events = []
    n = 2
    for target in TARGETS:
        while n < target:
            index = int(edge_rng.integers(len(edges)))
            edge = edges[index]
            edges[index] = edges[-1]
            edges.pop()
            if branch == "shuffle":
                diamond = bool(sequence[len(events)])
            elif branch == "lineage":
                parent = tags[index]
                tags[index] = tags[-1]
                tags.pop()
                fresh = bool(gadget_rng.random() < p / 100)
                diamond = parent if memory_rng.random() < .75 else fresh
            else:
                diamond = bool(gadget_rng.random() < p / 100)
            patch, n = insert(edge, GADGETS["D" if diamond else "T"][0], n)
            edges.extend(patch)
            if branch == "lineage":
                tags.extend([diamond] * len(patch))
            events.append(diamond)
        yield n, edges.copy(), np.asarray(events, dtype=bool)


def shuffled(events, rep):
    order = events.copy()
    start = 0
    generator = seed(2, rep, 3)
    for target in TARGETS:
        end = (target - 2) // 4
        order[start:end] = generator.permutation(order[start:end])
        assert order[start:end].sum() == events[start:end].sum()
        start = end
    return order


def cheap(edges, n, p, rep, family, generation):
    A, degree = core.adjacency(edges, n)
    assert len(edges) == 6**generation
    assert degree.max() <= 3
    return {
        "graph_sha256": hash_edges(edges),
        "n": n,
        "edge_count": len(edges),
        "degree_histogram": np.bincount(degree.astype(int)).tolist(),
        "geometry": core.distance_and_diffusion(A, degree, model_number(family, p), rep, generation),
        "bridges": core.bridges(A, degree)[0],
    }


def history(p, rep, family):
    start_time = time.monotonic()
    branches = ("iid",) if family == 1 else ("lineage", "shuffle")
    prior = None
    for branch in branches:
        name = label(family, p, rep, branch)
        seq = shuffled(prior, rep) if branch == "shuffle" else None
        for generation, (n, edges, events) in zip(GENERATIONS, growth(p, rep, family, branch, seq)):
            perturb = core.Perturbation(edges, n, seed(family, rep, 10 + generation, p))
            old_deg = np.bincount(np.asarray(edges).ravel(), minlength=n)
            for fraction in (0., .02, .10):
                info = perturb.advance(fraction)
                if fraction == .02:
                    intermediate = info
                    continue
                tag = "base" if fraction == 0 else "10"
                path = DATA / name / f"g{generation}-{tag}.json"
                if path.exists():
                    continue
                row = dict(family=family, p=p, history=rep, branch=branch, generation=generation,
                           fraction=fraction, perturbation=info, D_count=int(events.sum()),
                           total_substitutions=len(events), realized_p=float(events.mean()))
                if fraction:
                    row["intermediate_2_percent"] = intermediate
                if info["reached"]:
                    row.update(cheap(perturb.edges, n, p, rep, family, generation))
                    new_deg = np.bincount(np.asarray(perturb.edges).ravel(), minlength=n)
                    assert np.array_equal(old_deg, new_deg)
                    atomic_edges(path.with_suffix(".npz"), perturb.edges, n)
                    row["snapshot_sha256"] = hash_file(path.with_suffix(".npz"))
                    row["status"] = "COMPUTED"
                else:
                    row["status"] = "BLOCKED"
                atomic_json(path, row)
            if branch == "shuffle":
                block_end = len(events)
                assert events.sum() == prior[:block_end].sum()
        if branch == "lineage":
            prior = events
            np.save(DATA / name / "gadget-sequence.npy", prior)
        elif branch == "shuffle":
            np.save(DATA / name / "gadget-sequence.npy", events)
    return dict(p=p, history=rep, family=family, seconds=time.monotonic()-start_time)


def get_rows(family, p, rep, branch):
    directory = DATA / label(family, p, rep, branch)
    return {
        (g, k): json.loads((directory / f"g{g}-{k}.json").read_text())
        for g in GENERATIONS for k in ("base", "10")
        if (directory / f"g{g}-{k}.json").exists()
    }


def relative(a, b):
    if a is None or b is None:
        return None
    return abs(b-a)/abs(a) if a else (0. if b == 0 else None)


def valid_changes(changes):
    return all(x is not None and x <= .20 for x in changes)


def exponent(row, key):
    value = row["geometry"][key]
    return None if value is None else value["exponent"]


def cheap_gate(family, p, rep, branch):
    rows = get_rows(family,p,rep,branch)
    if len(rows) != 8 or any(r["status"] != "COMPUTED" for r in rows.values()):
        return dict(status="UNAVAILABLE", reason="missing or blocked cheap row")
    a,b = (fit([rows[g,k] for g in GENERATIONS]) for k in ("base","10"))
    checks = [
        a["alpha"]>0, b["alpha"]>0,
        a["power_relative_error"]<a["logarithmic_relative_error"],
        b["power_relative_error"]<b["logarithmic_relative_error"],
    ]
    changes = [relative(a["alpha"],b["alpha"])]
    missing = False
    for g in (5,6):
        base,after = rows[g,"base"],rows[g,"10"]
        changes.append(relative(base["geometry"]["mean_distance"],after["geometry"]["mean_distance"]))
        for key in ("dh","dw"):
            x,y = exponent(base,key),exponent(after,key)
            if x is None or y is None:
                missing = True
            elif key=="dh":
                checks.extend([x>0,y>0])
            changes.append(relative(x,y))
    if not all(checks) or any(c is not None and c>.20 for c in changes):
        status="FAIL"
    elif missing or not valid_changes(changes):
        status="UNAVAILABLE"
    else:
        status="PASS"
    return dict(status=status, base_fit=a, perturbed_fit=b, relative_changes=changes,
                checks=checks, volume_fit_missing=missing)


def full_task(task):
    family,p,rep,branch,g,k=task
    start=time.monotonic()
    directory=DATA/label(family,p,rep,branch)
    output=directory/f"g{g}-{k}-full.json"
    if output.exists():
        return dict(task=task, status="EXISTS")
    if k=="random":
        source=directory/f"g{g}-base.npz"
        with np.load(source) as d:
            n=int(d["n"]); original=d["edges"]
        degree=np.bincount(original.ravel(),minlength=n)
        edges,info=core.random_graph(degree,seed(family,rep,400+g,p))
        if edges is None:
            atomic_json(output,dict(status="BLOCKED",random_control=info))
            return dict(task=task,status="BLOCKED")
        A,degree2=core.adjacency(edges,n)
        assert np.array_equal(degree,degree2)
        atomic_edges(output.with_suffix(".npz"),edges,n)
        lap=(eye(n)-diags(1/np.sqrt(degree2))@A@diags(1/np.sqrt(degree2))).tocsr()
        result=dict(status="COMPUTED",random_control=info,graph_sha256=hash_edges(edges),
                    snapshot_sha256=hash_file(output.with_suffix(".npz")),
                    spectrum=core.spectrum(lap,degree2,model_number(family,p)+1000,rep,g),
                    projector_status="UNVERIFIED; ancillary random projectors not scheduled")
    else:
        src=directory/f"g{g}-{k}.json"
        basic=json.loads(src.read_text())
        with np.load(src.with_suffix(".npz")) as d:
            n=int(d["n"]); edges=d["edges"]
        assert hash_edges(edges)==basic["graph_sha256"]
        A,degree=core.adjacency(edges,n)
        lap=(eye(n)-diags(1/np.sqrt(degree))@A@diags(1/np.sqrt(degree))).tocsr()
        bridge,masks=core.bridges(A,degree)
        assert bridge["F64"]==basic["bridges"]["F64"]
        model=model_number(family,p)
        result=dict(status="COMPUTED",graph_sha256=basic["graph_sha256"],
                    spectrum=core.spectrum(lap,degree,model,rep,g),
                    modes=core.projectors(lap,A,degree,masks,model,rep,g))
    result["seconds"]=time.monotonic()-start
    atomic_json(output,result)
    return dict(task=task,status=result["status"],seconds=result["seconds"])


def primary_tasks(histories, selected=None):
    tasks=[]
    for p in P_GRID if selected is None else selected:
        if p==0:
            continue
        eligible=[rep for rep in histories if cheap_gate(1,p,rep,"iid")["status"]=="PASS"]
        if len(eligible)<4:
            continue
        for rep in eligible:
            for g in (5,6):
                tasks.extend([(1,0,rep,"iid",g,"base"),(1,p,rep,"iid",g,"base"),
                              (1,p,rep,"iid",g,"10"),(1,p,rep,"iid",g,"random")])
    return list(dict.fromkeys(tasks))


def full_gate(family,p,rep,branch):
    before=cheap_gate(family,p,rep,branch)
    if before["status"]!="PASS":
        return before["status"]
    rows=get_rows(family,p,rep,branch)
    trows=get_rows(1,0,rep,"iid")
    complete=True
    passes=[]
    for g in (5,6):
        paths=[DATA/label(family,p,rep,branch)/f"g{g}-{k}-full.json" for k in ("base","10","random")]
        paths.append(DATA/label(1,0,rep,"iid")/f"g{g}-base-full.json")
        if not all(path.exists() for path in paths) or (g,"base") not in trows:
            complete=False;continue
        a,b,c,t=[json.loads(path.read_text()) for path in paths]
        if any(x["status"]!="COMPUTED" for x in (a,b,c,t)):
            complete=False;continue
        specs=[x["spectrum"]["plateau"] for x in (a,b,c)]
        x,y,z=specs
        passes.extend([x["octaves"]>=2,y["octaves"]>=2,z["octaves"]<2])
        changes=[relative(x["octaves"],y["octaves"]),relative(x["median"],y["median"])]
        if any(d is not None and d>.20 for d in changes):
            passes.append(False)
        elif not valid_changes(changes):
            complete=False
        for x in (a,b,t):
            for rank in ("8","16"):
                if x.get("modes",{}).get(rank,{}).get("status")!="COMPUTED":
                    complete=False
        if all(x.get("modes",{}).get("16",{}).get("status")=="COMPUTED" for x in (a,b,t)):
            shares=[x["modes"]["16"]["trap_share"]["64"] for x in (a,b,t)]
            traps=[rows[g,k]["bridges"]["F64"] for k in ("base","10")]
            ttrap=trows[g,"base"]["bridges"]["F64"]
            passes.extend([shares[0]<shares[2],shares[1]<shares[2],
                           traps[0]<ttrap,traps[1]<ttrap])
    return "FAIL" if not all(passes) else ("PASS" if complete else "UNAVAILABLE")


def run_tasks(function, tasks, workers, budget):
    start=time.monotonic()
    # Submit only a bounded window, so the session budget can checkpoint accurately.
    pending=iter(tasks)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        active={}
        for _ in range(workers):
            task=next(pending,None)
            if task is not None:
                active[pool.submit(function,*task) if function is history else pool.submit(function,task)]=task
        while active:
            future=next(as_completed(active))
            task=active.pop(future)
            try:
                print(json.dumps(future.result()),flush=True)
            except Exception as exc:
                print(json.dumps(dict(task=task,error=repr(exc))),flush=True)
                atomic_json(HERE/f"failure-{time.time_ns()}.json",
                            dict(task=task,error=repr(exc)))
            if time.monotonic()-start<budget:
                task=next(pending,None)
                if task is not None:
                    active[pool.submit(function,*task) if function is history else pool.submit(function,task)]=task
    print("Elapsed seconds:",time.monotonic()-start,flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=["primary","lineage","depth","confirm"])
    parser.add_argument("--workers",type=int,default=3,choices=[1,2,3])
    parser.add_argument("--budget",type=float,default=1200)
    args=parser.parse_args()
    if args.stage=="primary":
        run_tasks(history,[(p,r,1) for p in P_GRID for r in range(61,67)],args.workers,args.budget)
    elif args.stage=="lineage":
        run_tasks(history,[(p,r,2) for p in LINEAGE_GRID for r in range(81,87)],args.workers,args.budget)
    elif args.stage=="depth":
        tasks=primary_tasks(range(61,67))
        run_tasks(full_task,tasks,args.workers,args.budget)
    else:
        candidates=[p for p in P_GRID[1:-1] if sum(full_gate(1,p,r,"iid")=="PASS" for r in range(61,67))>=4]
        adjacent=[p for p,q in zip(P_GRID[1:-1],P_GRID[2:-1]) if p in candidates and q in candidates]
        selected=sorted(set(adjacent+[P_GRID[P_GRID.index(p)+1] for p in adjacent]))
        if not selected:
            print("Confirmation gated: no adjacent provisional interior pair.")
            return
        start=time.monotonic()
        run_tasks(history,[(p,r,1) for p in [0,*selected] for r in range(71,77)],
                  args.workers,args.budget)
        remaining=args.budget-(time.monotonic()-start)
        if remaining>0:
            run_tasks(full_task,primary_tasks(range(71,77),selected),args.workers,remaining)


if __name__=="__main__":
    main()
