"""Serial bounded D01-R3 benchmark matrix with explicit partial outcomes."""
from pathlib import Path
import argparse
import json
import shutil
import subprocess
import sys
import time

from fixture import HERE,safe_root,write_json
from bigbench import enforce_resources,headroom
from compare import compare_pair
from native import sha

ORDER=((0,"base"),(1,"base"),(0,"10"),(1,"10"),
       (2,"base"),(3,"base"),(4,"base"),(5,"base"))


def execute(command,label,log_dir,root,deadline,timeout):
    while time.monotonic()<deadline and not headroom(root)["ok"]:
        time.sleep(min(10,max(0,deadline-time.monotonic())))
    available=headroom(root)
    if time.monotonic()>=deadline:
        return dict(status="NOT_RUN_BUDGET",headroom=available)
    timeout=min(timeout,max(1,deadline-time.monotonic()))
    start=time.perf_counter()
    log=log_dir/(label+".log")
    if log.exists():
        raise ValueError("refusing to overwrite attempt log")
    with log.open("wb") as stream:
        try:
            proc=subprocess.run([sys.executable,*command],stdout=stream,stderr=subprocess.STDOUT,
                                timeout=timeout,check=False)
            result=dict(status="EXITED" if proc.returncode==0 else "FAILED_PROCESS",returncode=proc.returncode)
        except subprocess.TimeoutExpired:
            result=dict(status="TIMEOUT",timeout=timeout)
    return dict(result,process_wall_seconds=time.perf_counter()-start,headroom=available,
                log=str(log.name),log_sha256=sha(log))


def run(root,output,minutes,max_fixtures,candidate_mode="cached",start_index=0,reference_mode="reference"):
    enforce_resources()
    root=safe_root(root)
    output=Path(output).absolute()
    output.mkdir(parents=True,exist_ok=True)
    logs=output/"logs"; logs.mkdir(exist_ok=True)
    deadline=time.monotonic()+minutes*60
    report=dict(order=ORDER,fixtures=[],reference_mode=reference_mode,candidate_mode=candidate_mode)
    status_path=output/("matrix-gap-only-status.json" if reference_mode=="gap_only" else "matrix-status.json")
    for index,(case,tag) in enumerate(ORDER):
        row=dict(case=case,tag=tag,methods=[])
        report["fixtures"].append(row)
        if index<start_index or index>=max_fixtures or time.monotonic()>=deadline:
            row["status"]="NOT_RUN_BUDGET"
            write_json(status_path,report)
            continue
        case_root=root/f"case{case}"
        base=case_root/"base-manifest.json"
        if not base.exists():
            if case_root.exists():
                row.update(status="HELD_PARTIAL_FIXTURE",reason="previous incomplete case must be retained")
                write_json(status_path,report)
                continue
            result=execute([str(HERE/"fixture.py"),"generate","--root",str(root),"--case",str(case)],
                           f"fixture-case{case}-base",logs,root,deadline,300)
            row["generation_attempt"]=result
            if result["status"]!="EXITED" or not base.exists():
                row["status"]="HELD_FIXTURE"
                write_json(status_path,report)
                continue
        shutil.copyfile(base,output/f"fixture-case{case}-base-manifest.json")
        if tag=="10":
            disturbance=case_root/"disturbance-manifest.json"
            if not disturbance.exists():
                # Never silently overwrite existing partial disturbance files.
                task_files=list((case_root/"data").rglob("*-10.npz"))
                if task_files:
                    row.update(status="HELD_PARTIAL_DISTURBANCE",reason="partial disturbance retained")
                    write_json(status_path,report)
                    continue
                result=execute([str(HERE/"fixture.py"),"disturb","--root",str(root),"--case",str(case)],
                               f"fixture-case{case}-10",logs,root,deadline,300)
                row["disturbance_attempt"]=result
                if result["status"]!="EXITED" or not disturbance.exists():
                    row["status"]="HELD_FIXTURE"
                    write_json(status_path,report)
                    continue
            shutil.copyfile(disturbance,output/f"fixture-case{case}-10-manifest.json")
        if reference_mode=="gap_only":
            row["unmodified_native_reference_status"]="NOT_RUN_REPLACEMENT_CONTROL"
        for mode in ((reference_mode,candidate_mode) if index%2==0 else (candidate_mode,reference_mode)):
            label=f"case{case}-{tag}-{mode}"
            receipt_path=output/(label+".receipt.json")
            if receipt_path.exists():
                receipt=json.loads(receipt_path.read_bytes())
                row["methods"].append(dict(mode=mode,status=receipt["status"],retained=True))
                continue
            result=execute([str(HERE/"full_probe.py"),"--root",str(root),"--case",str(case),
                            "--tag",tag,"--mode",mode,"--output",str(output)],label,logs,root,deadline,600)
            if not receipt_path.exists():
                write_json(receipt_path,dict(case=case,tag=tag,mode=mode,**result))
            receipt=json.loads(receipt_path.read_bytes())
            row["methods"].append(dict(mode=mode,status=receipt["status"],attempt=result))
            print(case,tag,mode,receipt["status"],receipt.get("overall_seconds"),flush=True)
            write_json(status_path,report)
        comparison=output/(f"case{case}-{tag}-gap_only-{candidate_mode}-comparison.json" if reference_mode=="gap_only" else f"case{case}-{tag}-reference-cached-comparison.json" if candidate_mode=="cached" else f"case{case}-{tag}-comparison.json")
        if not comparison.exists():
            try:
                result=compare_pair(output,case,tag,reference_mode=reference_mode,candidate_mode=candidate_mode)
            except Exception as error:
                result=dict(case=case,tag=tag,status="COMPARISON_ERROR",reason=repr(error))
            write_json(comparison,result)
        else:
            result=json.loads(comparison.read_bytes())
        row["status"]=result["status"]
        print(case,tag,row["status"],flush=True)
        write_json(status_path,report)
    return report


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--minutes",type=float,required=True)
    p.add_argument("--max-fixtures",type=int,default=len(ORDER))
    p.add_argument("--start-index",type=int,default=0)
    p.add_argument("--candidate-mode",choices=("corrected","cached"),default="cached")
    p.add_argument("--reference-mode",choices=("reference","gap_only"),default="reference")
    args=p.parse_args()
    run(args.root,args.output,args.minutes,args.max_fixtures,args.candidate_mode,args.start_index,args.reference_mode)
