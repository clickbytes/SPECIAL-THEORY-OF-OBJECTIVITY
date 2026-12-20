"""Fresh grammar-B exploratory graph fixtures using frozen native growth."""
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import patch
import argparse
import hashlib
import json
import os
import resource
import sys
import time

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
sys.path.insert(0,str(HERE.parent/"next-decision-N-supplement"))
import mechanisms as m
import runner
import campaign
import scaling
from native import sha,graph_hash,check_graph
from bigbench import headroom,enforce_resources

ENTROPY=0x4e334247
CASES=(("uniform_edge","single_edge"),("synchronous_generation","single_edge"),
       ("uniform_edge","path_2"),("synchronous_generation","path_2"),
       ("uniform_edge","triangle"),("synchronous_generation","triangle"))


@dataclass(frozen=True)
class ScratchTask(m.Task):
    @property
    def key(self):
        return "D01-R3-EXPLORATORY-"+super().key


def task_for(case):
    schedule,start=CASES[case]
    return ScratchTask(family=50,history=208,root=0,q=50,a=25,b=25,kernel="candidate",
                       grammar="B",schedule=schedule,initial_graph=start)


def words(case,stream,diagnostic=False):
    return [ENTROPY,int(case),int(stream),int(diagnostic)]


def rng_for(case):
    return lambda task,stream,diagnostic=False: np.random.default_rng(words(case,stream,diagnostic))


def safe_root(root):
    root=Path(root).absolute()
    if root.resolve()!=root or root.is_symlink() or root.is_relative_to(LAB) or LAB.is_relative_to(root):
        raise ValueError("fixture root must be isolated from source/native tree")
    # Explicit scratch marker required; no arbitrary native paths.
    if not (root/"D01-R3-EXPLORATORY").is_file():
        raise ValueError("missing exploratory workspace marker")
    return root


def source_manifest():
    sources=[HERE/"fixture.py",LAB/"runner.py",LAB/"mechanisms.py",LAB/"models.json",
             LAB/"campaign.py",LAB/"scaling.py"]
    return {str(p.relative_to(LAB)):sha(p) for p in sources}


def entries(folder):
    return [dict(path=p.name,size=p.stat().st_size,sha256=sha(p)) for p in sorted(folder.iterdir()) if p.is_file()]


def write_json(path,value):
    temp=path.with_suffix(".tmp")
    temp.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    os.replace(temp,path)


def row_snapshot(task,folder,g,n,edges,arrays,tag,base_sha=None,perturbation=None):
    stem=f"g{g}-{tag}"
    path=folder/(stem+".npz")
    m.mg4.run.atomic_edges(path,edges,n)
    snapshot=sha(path)
    graph=graph_hash(np.asarray(edges,dtype=np.int64))
    row=dict(status="COMPUTED",task=task.as_dict(),generation=g,n=n,
             graph_sha256=graph,snapshot_sha256=snapshot,
             exploratory_namespace=ENTROPY,tag=tag)
    if perturbation:
        row["perturbation"]=perturbation
    write_json(folder/(stem+".json"),row)
    event_index=(n-m.TrackedGraph(task.root,campaign.grammar(task),task.initial_graph).initial_n)//4
    runner.write_snapshot_metadata(folder,g,task,dict(n=n,M=len(edges),event_index=event_index),
                                   arrays if tag=="base" else {},graph,native_snapshot_sha256=snapshot,
                                   source_snapshot_sha256=base_sha,branch=tag,
                                   metadata_status="COMPLETE" if tag=="base" else "BLOCKED_TRANSFER")
    return dict(g=g,tag=tag,n=n,m=len(edges),graph_sha256=graph,snapshot_sha256=snapshot,
                event_index=event_index,metadata_status="COMPLETE" if tag=="base" else "BLOCKED_TRANSFER")


def validate_current(task,g,tag):
    n,edges,row=scaling._graph(task,g,tag)
    path=runner.cheap_path(task,g,tag).with_suffix(".npz")
    if row["snapshot_sha256"]!=sha(path):
        raise ValueError("snapshot payload digest mismatch")
    meta=scaling._snapshot_metadata(task,g,tag,n,edges)
    expected="VERIFIED" if tag=="base" else "BLOCKED_TRANSFER"
    if meta["status"]!=expected:
        raise ValueError("metadata status mismatch")
    degree=check_graph(n,edges)
    return n,edges,degree,meta


def generate(root,case):
    enforce_resources()
    root=safe_root(root)
    if not headroom(root)["ok"]:
        raise RuntimeError("resource headroom insufficient")
    task=task_for(case)
    # Never use a native production task ID or native RNG.
    if any(task.key in row["id"] for name in ("tasks.jsonl","tasks-addendum.jsonl")
           for row in campaign.load_jsonl(LAB/name)):
        raise ValueError("scratch key collision")
    case_root=root/f"case{case}"
    folder=case_root/"data"/task.key
    if case_root.exists():
        raise ValueError("fixture case already exists")
    folder.mkdir(parents=True)
    records=[]; timings=[]
    start=time.perf_counter()
    with patch.object(runner,"DATA",case_root/"data"),patch.object(m,"rng",rng_for(case)):
        current=time.perf_counter()
        for g,(n,edges,events,ages,local) in zip(m.ALL_GENERATIONS,
                                                runner.growth(task,grammar=campaign.grammar(task),detailed=False)):
            growth_time=time.perf_counter()-current
            arrays=local["_snapshot_arrays"]
            edges=np.asarray(edges,dtype="<i8")
            records.append(row_snapshot(task,folder,g,n,edges,arrays,"base"))
            # Verify real file/metadata checks and ordered edges before the benchmark.
            vn,ve,_,meta=validate_current(task,g,"base")
            assert vn==n and np.array_equal(ve,edges)
            timings.append(dict(g=g,growth_seconds=growth_time,write_verify_seconds=time.perf_counter()-current-growth_time))
            print(case,g,n,"fixture verified",flush=True)
            del arrays,meta,ve,edges,local
            current=time.perf_counter()
    manifest=dict(case=case,task_key=task.key,api_task=task.as_dict(),namespace=ENTROPY,
                  growth_seed_words=[words(case,stream) for stream in range(4)],
                  source_hashes=source_manifest(),snapshots=records,files=entries(folder),
                  generation_timings=timings,total_seconds=time.perf_counter()-start,
                  peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    write_json(case_root/"base-manifest.json",manifest)
    return manifest


def disturb(root,case):
    enforce_resources()
    root=safe_root(root)
    if case>1:
        raise ValueError("disturbance subset restricted to single-edge cells")
    task=task_for(case)
    case_root=root/f"case{case}"
    folder=case_root/"data"/task.key
    base=json.loads((case_root/"base-manifest.json").read_bytes())
    for item in base["files"]:
        if sha(folder/item["path"])!=item["sha256"]:
            raise ValueError("base fixture changed")
    if (case_root/"disturbance-manifest.json").exists():
        raise ValueError("disturbance already exists")
    records=[]; before=time.perf_counter()
    with patch.object(runner,"DATA",case_root/"data"):
        for g in m.ALL_GENERATIONS:
            n,edges,degree,meta=validate_current(task,g,"base")
            source=scaling._graph(task,g,"base")[2]
            perturb=m.mg4.run.core.Perturbation(edges,n,np.random.default_rng(words(case,10+g,True)))
            intermediate=perturb.advance(.02); result=perturb.advance(.10)
            if not result["reached"]:
                raise RuntimeError("disturbance target unavailable")
            rewired=np.asarray(perturb.edges,dtype="<i8")
            row=row_snapshot(task,folder,g,n,rewired,{},"10",source["snapshot_sha256"],
                             {"intermediate":intermediate,"final":result})
            dn,de,dd,dm=validate_current(task,g,"10")
            assert dn==n and np.array_equal(de,rewired) and np.array_equal(degree,dd)
            records.append(dict(row,perturbation={"intermediate":intermediate,"final":result}))
            print(case,g,"disturbance verified",flush=True)
            del edges,degree,meta,perturb,rewired,de,dd,dm
    files=[entry for entry in entries(folder) if "-10" in entry["path"]]
    manifest=dict(case=case,base_manifest_sha256=sha(case_root/"base-manifest.json"),
                  snapshots=records,files=files,total_seconds=time.perf_counter()-before,
                  peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    write_json(case_root/"disturbance-manifest.json",manifest)
    return manifest


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage",choices=("generate","disturb"))
    p.add_argument("--root",required=True)
    p.add_argument("--case",type=int,choices=range(6),required=True)
    args=p.parse_args()
    result=generate(args.root,args.case) if args.stage=="generate" else disturb(args.root,args.case)
    print(json.dumps({key:result[key] for key in ("case","total_seconds","peak_kib")}))
