"""MG-REL-03 A4 independent spectral and projector checkpoints at g6/g7."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import json
import subprocess
import sys
import time

import numpy as np
from scipy.sparse import diags, eye

import extend
import run

HERE=run.HERE
DATA=extend.DATA
REPS=range(101,107)


def setup_t(rep):
    extend.configure()
    folder=DATA/run.label(5,0,rep,"iid")
    for g,(n,edges,events) in zip(extend.GENERATIONS,run.growth(0,rep,5,"iid")):
        if g<6:continue
        row_path=folder/f"g{g}-base.json"
        if row_path.exists():continue
        A,d=run.core.adjacency(edges,n)
        result=dict(family=5,p=0,history=rep,branch="iid",generation=g,
                    fraction=0,graph_sha256=run.hash_edges(edges),n=n,
                    D_count=int(events.sum()),status="COMPUTED",bridges=run.core.bridges(A,d)[0])
        run.atomic_edges(row_path.with_suffix(".npz"),edges,n)
        result["snapshot_sha256"]=run.hash_file(row_path.with_suffix(".npz"))
        run.atomic_json(row_path,result)


def job(rep,g,branch,tag,kind):
    extend.configure()
    p=0 if branch=="iid" else 75
    folder=DATA/run.label(5,p,rep,branch)
    result_path=folder/f"g{g}-{tag}-{kind}.json"
    if result_path.exists():return
    start=time.monotonic()
    source=folder/f"g{g}-{tag if tag!='random' else 'base'}.json"
    basic=json.loads(source.read_text())
    with np.load(source.with_suffix(".npz")) as data:
        n=int(data["n"]);edges=data["edges"]
    assert basic["graph_sha256"]==run.hash_edges(edges)
    model=run.model_number(5,p)
    if tag=="random":
        degree=np.bincount(edges.ravel(),minlength=n)
        random_edges,info=run.core.random_graph(degree,run.seed(5,rep,400+g,p))
        if random_edges is None:
            run.atomic_json(result_path,dict(status="BLOCKED",control=info))
            return
        edges=random_edges
        run.atomic_edges(result_path.with_suffix(".npz"),edges,n)
    A,d=run.core.adjacency(edges,n)
    lap=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
    zero=np.sqrt(d/d.sum())
    assert np.linalg.norm(lap@zero)<1e-10
    result=dict(status="COMPUTED",graph_sha256=run.hash_edges(edges),source_graph_sha256=basic["graph_sha256"],
                history=rep,generation=g,branch=branch,tag=tag,kind=kind)
    if tag=="random":
        assert np.array_equal(d,degree)
        result["control"]=info
        result["snapshot_sha256"]=run.hash_file(result_path.with_suffix(".npz"))
        model+=1000
    if kind=="spectrum":
        result["spectrum"]=run.core.spectrum(lap,d,model,rep,g)
    else:
        bridges,masks=run.core.bridges(A,d)
        assert bridges["F64"]==basic["bridges"]["F64"]
        result["modes"]=run.core.projectors(lap,A,d,masks,model,rep,g)
    result["seconds"]=time.monotonic()-start
    run.atomic_json(result_path,result)
    print(json.dumps(dict(rep=rep,g=g,branch=branch,tag=tag,kind=kind,
                          seconds=result["seconds"])),flush=True)


def tasks_for(rep,g):
    # For each history, complete the spectral controls before eigensolver
    # feasibility is allowed to consume the remaining time.
    tasks=[(rep,g,"iid","base","spectrum")]
    for branch in ("lineage","shuffle"):
        tasks.extend((rep,g,branch,k,"spectrum") for k in ("base","10","random"))
    tasks.append((rep,g,"iid","base","modes"))
    for branch in ("lineage","shuffle"):
        tasks.extend((rep,g,branch,k,"modes") for k in ("base","10"))
    return tasks


def task_order():
    tasks=[]
    for rep in (101,102):
        tasks.extend(tasks_for(rep,7))
    for rep in REPS:
        tasks.extend(tasks_for(rep,6))
    for rep in (103,104,105,106):
        tasks.extend(tasks_for(rep,7))
    return tasks


def launch_job(task,deadline):
    rep,g,branch,tag,kind=task
    logfile=HERE/"a4-logs"/f"{rep}-g{g}-{branch}-{tag}-{kind}.log"
    logfile.parent.mkdir(exist_ok=True)
    time_left=deadline-time.monotonic()
    if time_left<=1:return dict(task=task,status="PENDING")
    try:
        with logfile.open("a") as out:
            result=subprocess.run([sys.executable,str(Path(__file__).resolve()),"job",
                            str(rep),str(g),branch,tag,kind],stdout=out,stderr=subprocess.STDOUT,
                            timeout=min(280,time_left))
        return dict(task=task,status="COMPUTED" if result.returncode==0 else "FAILED",
                    exit_code=result.returncode,log=str(logfile.relative_to(HERE)))
    except subprocess.TimeoutExpired:
        info=dict(task=task,status="UNVERIFIED_TIMEOUT",log=str(logfile.relative_to(HERE)))
        run.atomic_json(logfile.with_suffix(".json"),info)
        return info


def schedule(budget,workers):
    deadline=time.monotonic()+budget
    with ThreadPoolExecutor(max_workers=workers) as pool:
        # Prepare independent T controls first; model and streams are fixed.
        def prep(rep):
            res=subprocess.run([sys.executable,str(Path(__file__).resolve()),"prep",str(rep)],
                               timeout=120,capture_output=True,text=True)
            return dict(prep=rep,exit_code=res.returncode,output=res.stdout+res.stderr)
        for future in as_completed([pool.submit(prep,r) for r in REPS]):
            print(json.dumps(future.result()),flush=True)
        for task_group in ([task for rep in (101,102) for task in tasks_for(rep,7)],
                           [task for rep in REPS for task in tasks_for(rep,6)],
                           [task for rep in (103,104,105,106) for task in tasks_for(rep,7)]):
            pending=iter(task_group)
            active={}
            for _ in range(workers):
                task=next(pending,None)
                if task is not None and time.monotonic()<deadline:
                    active[pool.submit(launch_job,task,deadline)]=task
            while active:
                future=next(as_completed(active));active.pop(future)
                print(json.dumps(future.result()),flush=True)
                if time.monotonic()<deadline:
                    task=next(pending,None)
                    if task is not None:active[pool.submit(launch_job,task,deadline)]=task


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=["prep","job","run"])
    parser.add_argument("args",nargs="*")
    parser.add_argument("--workers",type=int,choices=[1,2,3],default=3)
    parser.add_argument("--budget",type=float,default=720)
    opts=parser.parse_args()
    if opts.stage=="prep":setup_t(int(opts.args[0]))
    elif opts.stage=="job":
        rep,g,branch,tag,kind=opts.args
        job(int(rep),int(g),branch,tag,kind)
    else:schedule(opts.budget,opts.workers)


if __name__=="__main__":
    main()
