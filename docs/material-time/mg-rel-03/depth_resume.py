"""Operational subset continuation of the frozen A4 tasks."""
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse
import json
import time
import depth_extension as depth


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generation",type=int,choices=(6,7),required=True)
    parser.add_argument("--workers",type=int,choices=(1,2,3),default=3)
    parser.add_argument("--budget",type=float,required=True)
    args=parser.parse_args()
    deadline=time.monotonic()+args.budget
    pending=iter(task for task in depth.task_order() if task[1]==args.generation)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        active={}
        for _ in range(args.workers):
            task=next(pending,None)
            if task is not None:active[pool.submit(depth.launch_job,task,deadline)]=task
        while active:
            future=next(as_completed(active));active.pop(future)
            print(json.dumps(future.result()),flush=True)
            if time.monotonic()<deadline:
                task=next(pending,None)
                if task is not None:active[pool.submit(depth.launch_job,task,deadline)]=task


if __name__=="__main__":
    main()
