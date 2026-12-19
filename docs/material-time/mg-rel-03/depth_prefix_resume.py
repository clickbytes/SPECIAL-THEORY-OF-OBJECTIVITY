"""Operational continuation of frozen A4 jobs with validated exact-prefix spectra."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

import depth_extension as depth
import run

HERE=depth.HERE


def result_path(task):
    rep,g,branch,tag,kind=task
    p=0 if branch=="iid" else 75
    return depth.DATA/run.label(5,p,rep,branch)/f"g{g}-{tag}-{kind}.json"


def launch(task, deadline):
    rep,g,branch,tag,kind=task
    log=HERE/"a4-logs"/f"{rep}-g{g}-{branch}-{tag}-{kind}.log"
    if result_path(task).exists():
        return dict(task=task,status="EXISTS")
    remain=deadline-time.monotonic()
    if remain<=1:
        return dict(task=task,status="PENDING")
    if kind=="spectrum":
        cmd=[sys.executable,str(HERE/"optimization/prefix_job.py"),str(rep),str(g),branch,tag]
    else:
        cmd=[sys.executable,str(HERE/"depth_extension.py"),"job",str(rep),str(g),branch,tag,kind]
    attempt=dict(task=task,command=cmd,log=str(log.relative_to(HERE)))
    print(json.dumps({**attempt,"status":"START"}),flush=True)
    try:
        with log.open("a") as out:
            out.write(json.dumps({**attempt,"status":"START"})+"\n")
            out.flush()
            completed=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,timeout=min(280,remain))
        state="COMPUTED" if completed.returncode==0 and result_path(task).exists() else "FAILED"
        outcome={**attempt,"status":state,"exit_code":completed.returncode}
    except subprocess.TimeoutExpired:
        outcome={**attempt,"status":"UNVERIFIED_TIMEOUT"}
    if outcome["status"]!="COMPUTED":
        run.atomic_json(log.with_suffix(".json"),outcome)
    return outcome


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2,3),default=3)
    parser.add_argument("--budget",type=float,required=True)
    args=parser.parse_args()
    deadline=time.monotonic()+args.budget
    pending=iter(task for task in depth.task_order() if task[1]==7 and not result_path(task).exists())
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        active={}
        for _ in range(args.workers):
            task=next(pending,None)
            if task is not None:active[pool.submit(launch,task,deadline)]=task
        while active:
            future=next(as_completed(active));active.pop(future)
            print(json.dumps(future.result()),flush=True)
            if time.monotonic()<deadline:
                task=next(pending,None)
                if task is not None:active[pool.submit(launch,task,deadline)]=task


if __name__=="__main__":
    main()
