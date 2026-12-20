"""Serial full reference/cached g3–g6 size-cost controls."""
from pathlib import Path
import argparse
import json
import sys
import time
from matrix import execute
from fixture import HERE,safe_root,write_json
from bigbench import enforce_resources
from compare import compare_pair


def run(root,output,minutes):
    enforce_resources()
    root=safe_root(root);output=Path(output).absolute();output.mkdir(exist_ok=True)
    logs=output/"logs";logs.mkdir(exist_ok=True)
    deadline=time.monotonic()+minutes*60
    report=[]
    for generation in (3,4,5,6):
        row=dict(generation=generation,methods=[]);report.append(row)
        if time.monotonic()>=deadline:
            row["status"]="NOT_RUN_BUDGET"
            write_json(output/"size-curve-status.json",report)
            continue
        for mode in (("reference","cached") if generation%2 else ("cached","reference")):
            label=f"case0-g{generation}-base-{mode}"
            receipt_path=output/(label+".receipt.json")
            if not receipt_path.exists():
                result=execute([str(HERE/"full_probe.py"),"--root",str(root),"--case","0","--tag","base",
                                "--generation",str(generation),"--mode",mode,"--output",str(output)],
                               label,logs,root,deadline,600)
                if not receipt_path.exists():
                    write_json(receipt_path,dict(generation=generation,mode=mode,**result))
            receipt=json.loads(receipt_path.read_bytes())
            row["methods"].append(dict(mode=mode,status=receipt["status"]))
            print(generation,mode,receipt["status"],receipt.get("overall_seconds"),flush=True)
        comparison=compare_pair(output,0,"base",candidate_mode="cached",generation=generation)
        path=output/f"case0-g{generation}-base-reference-cached-comparison.json"
        if not path.exists():
            write_json(path,comparison)
        row["status"]=comparison["status"]
        print(generation,comparison["status"],flush=True)
        write_json(output/"size-curve-status.json",report)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True);p.add_argument("--output",required=True)
    p.add_argument("--minutes",type=float,required=True)
    args=p.parse_args();run(args.root,args.output,args.minutes)
