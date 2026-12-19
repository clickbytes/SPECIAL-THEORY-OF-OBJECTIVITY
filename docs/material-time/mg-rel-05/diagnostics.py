"""E1 fixed native A4 diagnostic cells and unchanged cheap/full gates."""
from dataclasses import replace
from pathlib import Path
import argparse
import json
import time

import numpy as np
import runner as r
import mechanisms as m
from scipy.sparse import diags, eye


FULL_GENERATIONS=(6,7)
RANDOM_MODEL_OFFSET=10**13


def planned_cells(tasks):
    """Fixed E1 cell list, deliberately independent of cheap gate outcomes."""
    for task in tasks:
        for g in FULL_GENERATIONS:
            if task.kernel == "pure_t":
                yield task,g,"base","spectrum"
                yield task,g,"base","modes"
            else:
                for tag in ("base","10","random"):
                    yield task,g,tag,"spectrum"
                for tag in ("base","10"):
                    yield task,g,tag,"modes"


def depth_path(task,g,tag,kind):
    return r.task_folder(task)/f"g{g}-{tag}-{kind}.json"


def depth_status(task,g,tag,kind):
    value=r.load_row(depth_path(task,g,tag,kind))
    if value is None:
        return "PENDING"
    if value["status"] == "COMPUTED" and kind == "modes" and any(
            value.get("modes",{}).get(rank,{}).get("status") != "COMPUTED" for rank in ("8","16")):
        return "UNVERIFIED_MODES"
    return value["status"]


def run_depth_cell(task,g,tag,kind):
    if g not in FULL_GENERATIONS or tag not in ("base","10","random") or kind not in ("spectrum","modes"):
        raise ValueError("Invalid E1 native cell")
    if tag == "random" and kind != "spectrum":
        raise ValueError("A4 requires random spectra; random projectors are ancillary")
    if task.kernel == "pure_t" and tag != "base":
        raise ValueError("Pure T is the A4 baseline comparator")
    r.configure(task)
    output=depth_path(task,g,tag,kind)
    if output.exists():
        return dict(task=task.as_dict(),generation=g,tag=tag,kind=kind,status=depth_status(task,g,tag,kind))
    source=r.cheap_path(task,g,"base" if tag=="random" else tag)
    basic=r.load_row(source)
    if basic is None:
        raise FileNotFoundError(f"Source cheap cell is pending: {source}")
    result=dict(task=task.as_dict(),family=task.family,history=task.history,generation=g,
                tag=tag,kind=kind,source_row_sha256=m.mg4.run.hash_file(source),status="COMPUTED")
    if basic["status"] != "COMPUTED":
        result.update(status="BLOCKED",reason="Source cheap perturbation blocked",source_status=basic["status"])
        m.mg4.run.atomic_json(output,result)
        return result
    snapshot=source.with_suffix(".npz")
    assert m.mg4.run.hash_file(snapshot)==basic["snapshot_sha256"]
    with np.load(snapshot) as data:
        n,edges=int(data["n"]),data["edges"]
    assert basic["graph_sha256"]==m.mg4.run.hash_edges(edges)
    result["source_graph_sha256"]=basic["graph_sha256"]
    result["source_snapshot_sha256"]=basic["snapshot_sha256"]
    model=task.model_word
    start=time.monotonic()
    if tag=="random":
        degree=np.bincount(edges.ravel(),minlength=n)
        edges,info=m.mg4.run.core.random_graph(degree,m.rng(task,400+g,diagnostic=True))
        result["control"]=info
        if edges is None:
            result["status"]="BLOCKED"
            m.mg4.run.atomic_json(output,result)
            return result
        assert np.array_equal(degree,np.bincount(np.asarray(edges).ravel(),minlength=n))
        m.mg4.run.atomic_edges(output.with_suffix(".npz"),edges,n)
        result["snapshot_sha256"]=m.mg4.run.hash_file(output.with_suffix(".npz"))
        model+=RANDOM_MODEL_OFFSET
    adjacency,degree=m.mg4.run.core.adjacency(edges,n)
    lap=(eye(n)-diags(1/np.sqrt(degree))@adjacency@diags(1/np.sqrt(degree))).tocsr()
    zero=np.sqrt(degree/degree.sum())
    assert np.linalg.norm(lap@zero)<1e-10
    result["graph_sha256"]=m.mg4.run.hash_edges(edges)
    if kind=="spectrum":
        result["spectrum"]=m.mg4.run.core.spectrum(lap,degree,model,task.history,g)
    else:
        bridge,masks=m.mg4.run.core.bridges(adjacency,degree)
        assert bridge["F64"]==basic["bridges"]["F64"]
        result["modes"]=m.mg4.run.core.projectors(lap,adjacency,degree,masks,model,task.history,g)
    result["seconds"]=time.monotonic()-start
    m.mg4.run.atomic_json(output,result)
    return dict(task=task.as_dict(),generation=g,tag=tag,kind=kind,status=depth_status(task,g,tag,kind),seconds=result["seconds"])


def measured(value):
    return value is not None and value["status"]=="COMPUTED"


def cheap_gate(task):
    """Exact A1 finite-size cheap gate from MG4 summarize.py, unchanged."""
    rows={(g,tag):r.load_row(r.cheap_path(task,g,tag)) for g in m.GENERATIONS for tag in ("base","10")}
    if not all(measured(row) for row in rows.values()):
        return dict(status="UNAVAILABLE",reason="missing or blocked extension row")
    source=m.mg4.run
    a,b=(source.fit([rows[g,tag] for g in (4,5,6,7)]) for tag in ("base","10"))
    checks=[a["alpha"]>0,b["alpha"]>0,a["power_relative_error"]<a["logarithmic_relative_error"],
            b["power_relative_error"]<b["logarithmic_relative_error"]]
    changes=[source.relative(a["alpha"],b["alpha"])]
    missing=False
    for g in (6,7):
        x,y=rows[g,"base"],rows[g,"10"]
        changes.append(source.relative(x["geometry"]["mean_distance"],y["geometry"]["mean_distance"]))
        for key in ("dh","dw"):
            ax,ay=source.exponent(x,key),source.exponent(y,key)
            if ax is None or ay is None:
                missing=True
            elif key=="dh":
                checks.extend([ax>0,ay>0])
            changes.append(source.relative(ax,ay))
    if not all(checks) or any(c is not None and c>.20 for c in changes):
        status="FAIL"
    elif missing or not source.valid_changes(changes):
        status="UNAVAILABLE"
    else:
        status="PASS"
    return dict(status=status,base_fit=a,perturbed_fit=b,relative_changes=changes,
                checks=checks,volume_fit_missing=missing)


def full_gate(task,pure_t=None):
    """Original A4 G1 gate, including pure T, random and complete rank-8/16 projectors."""
    cheap=cheap_gate(task)
    if task.kernel=="pure_t":
        return dict(status="REFERENCE",cheap=cheap)
    if cheap["status"]!="PASS":
        return dict(status=cheap["status"],cheap=cheap)
    if pure_t is None:
        pure_t=replace(task,root=0,kernel="pure_t",match_kernel=None)
    if (pure_t.family,pure_t.history,pure_t.grammar,pure_t.kernel)!=(task.family,task.history,task.grammar,"pure_t"):
        raise ValueError("T control must match family, history and grammar")
    checks=[]
    details=[]
    source=m.mg4.run
    for g in FULL_GENERATIONS:
        spec=[r.load_row(depth_path(task,g,tag,"spectrum")) for tag in ("base","10","random")]
        spec.append(r.load_row(depth_path(pure_t,g,"base","spectrum")))
        modes=[r.load_row(depth_path(task,g,tag,"modes")) for tag in ("base","10")]
        modes.append(r.load_row(depth_path(pure_t,g,"base","modes")))
        record=dict(g=g,checks={},plateaux={},PR={},trap_share={})
        for name,value in zip(("base","10","random","T"),spec):
            record["plateaux"][name]=value["spectrum"]["plateau"] if measured(value) else None
        a,b,c=(record["plateaux"][key] for key in ("base","10","random"))
        record["checks"]["plateau_minimum"]=None if a is None or b is None else a["octaves"]>=2 and b["octaves"]>=2
        record["checks"]["random_distinction"]=None if c is None else c["octaves"]<2
        record["checks"]["T_spectrum_available"]=None if record["plateaux"]["T"] is None else True
        changes=[source.relative(a[key],b[key]) for key in ("octaves","median")] if a is not None and b is not None else [None,None]
        record["checks"]["spectral_change"]=False if any(x is not None and x>.20 for x in changes) else (None if any(x is None for x in changes) else True)
        record["spectral_relative_changes"]=changes
        mode_ok=[]
        for name,value in zip(("base","10","T"),modes):
            for rank in ("8","16"):
                item=value.get("modes",{}).get(rank) if measured(value) else None
                mode_ok.append(item is not None and item.get("status")=="COMPUTED")
                if rank=="16":
                    record["PR"][name]=item["PR"] if measured(item) else None
                    record["trap_share"][name]=item["trap_share"]["64"] if measured(item) else None
        record["checks"]["projector"]=True if all(mode_ok) else None
        shares=record["trap_share"]
        record["checks"]["trap_share"]=None if any(v is None for v in shares.values()) else shares["base"]<shares["T"] and shares["10"]<shares["T"]
        t_basic=r.load_row(r.cheap_path(pure_t,g,"base"))
        record["checks"]["trap_fraction"]=None if not measured(t_basic) else all(
            r.load_row(r.cheap_path(task,g,tag))["bridges"]["F64"]<t_basic["bridges"]["F64"] for tag in ("base","10"))
        checks.extend(record["checks"].values())
        details.append(record)
    status="FAIL" if False in checks else ("UNAVAILABLE" if None in checks else "PASS")
    return dict(status=status,cheap=cheap,details=details)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-json",required=True)
    parser.add_argument("--generation",type=int,choices=FULL_GENERATIONS)
    parser.add_argument("--tag",choices=("base","10","random"))
    parser.add_argument("--kind",choices=("spectrum","modes"))
    parser.add_argument("--gate",action="store_true")
    args=parser.parse_args()
    task=m.Task(**json.loads(Path(args.task_json).read_text()))
    if args.gate:
        print(json.dumps(full_gate(task)))
    else:
        if None in (args.generation,args.tag,args.kind):
            parser.error("A full cell requires generation, tag and kind")
        print(json.dumps(run_depth_cell(task,args.generation,args.tag,args.kind)),flush=True)


if __name__=="__main__":
    main()
