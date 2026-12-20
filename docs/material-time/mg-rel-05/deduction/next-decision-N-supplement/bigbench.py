"""One matched frozen/new benchmark per verified production-size fixture."""
import argparse
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from native import HERE,NativeCatalog,sha

sys.path.insert(0,str(HERE.parent/"next-decision-N-correction"))
from benchmark import legacy,parity
from corrected import propagate,scaling


def headroom(path):
    available=int(next(line.split()[1] for line in Path("/proc/meminfo").read_text().splitlines()
                       if line.startswith("MemAvailable:")))*1024
    load=float(Path("/proc/loadavg").read_text().split()[0])
    cpu=os.cpu_count()
    disk=shutil.disk_usage(path).free
    return dict(mem_available=available,load=load,cpus=cpu,disk_free=disk,
                ok=(available>=7*1024**3 and cpu is not None and cpu-load>=4 and disk>=15*1024**3))


def enforce_resources():
    if resource.getrlimit(resource.RLIMIT_AS)[0] > 3*1024**3 or resource.getrlimit(resource.RLIMIT_AS)[0]<0:
        raise RuntimeError("3 GiB VM cap required")
    if any(os.environ.get(key)!="1" for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")):
        raise RuntimeError("single BLAS threads required")
    if os.nice(0)<10:
        raise RuntimeError("nice at least 10 required")


def worker(snapshot,expected_sha,source_file,method,output):
    enforce_resources()
    snapshot=Path(snapshot)
    if sha(snapshot)!=expected_sha:
        raise ValueError("isolated snapshot hash mismatch")
    with np.load(snapshot,allow_pickle=False) as data:
        n=int(data["n"])
        edges=np.asarray(data["edges"],dtype="<i8")
    ids=json.loads(Path(source_file).read_text())
    start=time.perf_counter()
    if method=="legacy":
        record=legacy(n,edges)
    else:
        record,_=propagate(n,edges,[201,n],source_override=ids)
    seconds=time.perf_counter()-start
    assert {key:value["source_vertex"] for key,value in record["sources"].items()}==ids
    payload=json.dumps(record,separators=(",",":"),allow_nan=False).encode()
    Path(output).write_bytes(payload)
    print(json.dumps(dict(status="COMPUTED",method=method,seconds=seconds,
                          peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          bytes=len(payload),source_ids=ids)))


def write_progress(path,report):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)


def run(root,output,minutes):
    enforce_resources()
    deadline=time.monotonic()+minutes*60
    cat=NativeCatalog(root)
    order=[(g,r,tag) for g in (6,7) for r in (0,1)
           for tag in (("base","10") if r==0 else ("10","base"))]
    report=dict(native_release_sha256=cat.release_hash,order=order,fixtures=[])
    output=Path(output)
    if output.exists():
        raise ValueError("benchmark evidence path already exists")
    with tempfile.TemporaryDirectory(dir=output.parent.resolve(),prefix=".benchmark-scratch-") as temp:
        temp=Path(temp)
        growth={}
        for i,(g,r,tag) in enumerate(order):
            probe=f"probe:f50-h201-r{r}-q05000-a02500-b02500-TD-candidate:g{g}:{tag}"
            fixture=dict(probe=probe,g=g,root=r,tag=tag,methods=[])
            report["fixtures"].append(fixture)
            if time.monotonic()>=deadline:
                fixture["status"]="NOT_RUN_BUDGET"
                write_progress(output,report)
                continue
            try:
                growth_id=cat.probe(probe)["dependencies"][0]
                if growth_id not in growth:
                    growth[growth_id]=cat.verified_growth(growth_id)
                n,edges,_,ref=cat.verify_snapshot(probe,growth[growth_id])
                fixture["input"]=ref
                snapshot=temp/"input.npz"
                shutil.copyfile(cat.root/ref["inputs"]["snapshot"]["path"],snapshot)
                assert sha(snapshot)==ref["snapshot_sha256"]
                ids={key:int(vec.argmax()) for key,vec in scaling._source_vectors(n,edges)[0].items()}
                source_file=temp/"sources.json"
                source_file.write_text(json.dumps(ids))
                fixture["source_ids"]=ids
                del edges
            except (ValueError,OSError,AssertionError,KeyError) as error:
                fixture.update(status="HELD_INPUT",reason=repr(error))
                write_progress(output,report)
                continue
            pair={}
            for method in (("legacy","corrected") if i%2==0 else ("corrected","legacy")):
                resources=headroom(temp)
                while not resources["ok"] and time.monotonic()<deadline:
                    time.sleep(min(10,max(0,deadline-time.monotonic())))
                    resources=headroom(temp)
                if time.monotonic()>=deadline:
                    fixture["methods"].append(dict(method=method,status="NOT_RUN_BUDGET",headroom=resources))
                    write_progress(output,report)
                    continue
                target=temp/f"{method}.json"
                timeout=min(420,max(1,deadline-time.monotonic()))
                start=time.perf_counter()
                try:
                    task=subprocess.run([sys.executable,__file__,"worker",str(snapshot),ref["snapshot_sha256"],
                                         str(source_file),method,str(target)],capture_output=True,text=True,
                                        timeout=timeout,check=True)
                    result=json.loads(task.stdout)
                    pair[method]=json.loads(target.read_text())
                except subprocess.TimeoutExpired:
                    result=dict(method=method,status="TIMEOUT",timeout=timeout)
                except subprocess.CalledProcessError as error:
                    result=dict(method=method,status="FAILED",returncode=error.returncode,stderr=error.stderr[-4000:])
                result["process_wall_seconds"]=time.perf_counter()-start
                result["headroom"]=resources
                fixture["methods"].append(result)
                print(g,r,tag,method,result["status"],round(result.get("seconds",0),3),flush=True)
                write_progress(output,report)
            if set(pair)=={"legacy","corrected"}:
                comparison=parity(pair["legacy"],pair["corrected"])
                fixture["comparison"]=comparison
                fixture["status"]=("PARITY_PASS" if comparison["max_numeric_discrepancy"]<=1e-10
                                   and not comparison["legacy_amplitude_mismatches"]
                                   and not comparison["legacy_energy_radius_mismatches"] else "PARITY_FAIL")
            else:
                fixture["status"]="INCOMPLETE"
            print(g,r,tag,fixture["status"],flush=True)
            write_progress(output,report)
    return report


if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        worker(*sys.argv[2:])
    else:
        parser=argparse.ArgumentParser(description=__doc__)
        parser.add_argument("--native-root",required=True)
        parser.add_argument("--output",type=Path,required=True)
        parser.add_argument("--minutes",type=float,required=True)
        args=parser.parse_args()
        run(args.native_root,args.output,args.minutes)
