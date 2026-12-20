"""Full native or distinct corrected probe on a fresh isolated fixture."""
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import argparse
import gzip
import json
import os
import resource
import shutil
import sys
import tempfile
import time
import traceback

import numpy as np

from fixture import HERE,LAB,ENTROPY,CASES,task_for,safe_root,source_manifest,write_json
from native import sha,digest,canonical
from bigbench import headroom,enforce_resources
import runner
import scaling

STAGES=("_graph","_snapshot_metadata","_walk","_ball_counts","_sampled_distance_scale",
        "_contract","_maximal_matching_map","propagation","_energy_density","_radius_summary",
        "_energy_radius_summary","_relaxation","_ancestry_summary","growing_generation_probe",
        "_tag_geometry_correlation","_atomic")


def timed(function,stats,name):
    traced=name in {"_walk","_ball_counts","_sampled_distance_scale","propagation","_relaxation","_ancestry_summary","growing_generation_probe"}
    def measure(*args,**kwargs):
        if traced:
            print("stage_start",name,stats["calls"]+1,file=sys.stderr,flush=True)
        start=time.perf_counter()
        try:
            return function(*args,**kwargs)
        finally:
            elapsed=time.perf_counter()-start
            stats["seconds"]+=elapsed
            stats["calls"]+=1
            if traced:
                print("stage_end",name,stats["calls"],round(elapsed,6),file=sys.stderr,flush=True)
    return measure


def code_manifest(mode):
    source=[HERE/"fixture.py",HERE/"full_probe.py",LAB/"scaling.py",LAB/"runner.py",
            LAB/"mechanisms.py",LAB/"models.json",
            HERE.parent/"next-decision-N-supplement/native.py"]
    if mode in ("corrected","cached","gap_only"):
        source.extend([HERE/"verified_relaxation.py",
                       HERE.parent/"next-decision-N-correction/corrected.py",
                       HERE.parent/"next-decision-N/admissibility.py",
                       HERE.parent/"next-decision-N-supplement/gap_index.py"])
    if mode in ("corrected","cached"):
        source.append(HERE/"stream_probe.py")
    if mode=="cached":
        source.extend([HERE/"bounded_cache.py",LAB/"scaling_exact_optimizations.py"])
    import scipy
    return dict(files={str(path.relative_to(LAB)):sha(path) for path in source},
                python=list(sys.version_info[:3]),numpy=np.__version__,scipy=scipy.__version__)


def verify_fixture(root,case,tag,generation=7):
    case_root=root/f"case{case}"
    task=task_for(case)
    folder=case_root/"data"/task.key
    manifest_path=case_root/"base-manifest.json"
    manifest=json.loads(manifest_path.read_bytes())
    if (manifest["case"]!=case or manifest["task_key"]!=task.key
            or manifest["source_hashes"]!=source_manifest()):
        raise ValueError("fixture source manifest mismatch")
    files=list(manifest["files"])
    manifest_sha=sha(manifest_path)
    source=next(row for row in manifest["snapshots"] if row["g"]==generation)
    if tag=="10":
        disturbance_path=case_root/"disturbance-manifest.json"
        disturbance=json.loads(disturbance_path.read_bytes())
        if disturbance["base_manifest_sha256"]!=manifest_sha:
            raise ValueError("disturbance source manifest mismatch")
        files.extend(disturbance["files"])
        source=next(row for row in disturbance["snapshots"] if row["g"]==generation)
    else:
        disturbance_path=None
    for entry in files:
        p=folder/entry["path"]
        if p.parent!=folder or not p.is_file() or p.is_symlink() or p.stat().st_size!=entry["size"] or sha(p)!=entry["sha256"]:
            raise ValueError("fixture artifact digest mismatch")
    files=[entry for entry in files if int(entry["path"].split("-")[0][1:])<=generation]
    return task,folder,files,dict(base_manifest_sha256=manifest_sha,
                                  disturbance_manifest_sha256=sha(disturbance_path) if disturbance_path else None,
                                  **source)


def atomic_gzip(path,value):
    raw=canonical(value)+b"\n"
    payload=gzip.compress(raw,compresslevel=6,mtime=0)
    temp=path.with_suffix(".tmp")
    with temp.open("wb") as stream:
        stream.write(payload);stream.flush();os.fsync(stream.fileno())
    os.replace(temp,path)
    return len(raw),len(payload)


def run(root,case,tag,mode,output,generation=7):
    enforce_resources()
    root=safe_root(root)
    if not headroom(root)["ok"]:
        raise RuntimeError("resource headroom insufficient")
    output=Path(output).absolute()
    output.mkdir(parents=True,exist_ok=True)
    label=f"case{case}-{tag}-{mode}" if generation==7 else f"case{case}-g{generation}-{tag}-{mode}"
    receipt_path=output/(label+".receipt.json")
    result_path=output/(label+".json.gz")
    if receipt_path.exists() or result_path.exists():
        raise ValueError("refusing to overwrite benchmark evidence")
    start=time.perf_counter()
    timing={};stats={};receipt=dict(case=case,schedule=CASES[case][0],initial_graph=CASES[case][1],tag=tag,mode=mode,generation=generation)
    try:
        verify_start=time.perf_counter()
        task,folder,files,source=verify_fixture(root,case,tag,generation)
        timing["input_verify_seconds"]=time.perf_counter()-verify_start
        revision=code_manifest(mode)
        identity=dict(schema="D01-R3-FULL-EXPLORATORY",mode=mode,task_key=task.key,
                      source=source,seed_words=[ENTROPY,case,100,generation,int(tag=="10")],
                      code_sha256=digest(revision),source_policy="legacy same-source engineering parity")
        receipt.update(id="MG5-D01-R3-X-"+digest(identity),identity=identity,code=revision)
        with tempfile.TemporaryDirectory(dir=root,prefix=f".{label}-") as temp,ExitStack() as stack:
            temp=Path(temp)
            target=temp/"data"/task.key
            target.mkdir(parents=True)
            copying=time.perf_counter()
            for item in files:
                shutil.copyfile(folder/item["path"],target/item["path"])
                if sha(target/item["path"])!=item["sha256"]:
                    raise ValueError("copied input hash mismatch")
            timing["input_copy_verify_seconds"]=time.perf_counter()-copying
            receipt["input_bytes"]=sum(item["size"] for item in files)
            stack.enter_context(patch.object(runner,"DATA",temp/"data"))
            stack.enter_context(patch.object(scaling,"_seed_words",return_value=identity["seed_words"]))
            stack.enter_context(patch.object(scaling,"_rng",return_value=np.random.default_rng(identity["seed_words"])))
            correlation=scaling._tag_geometry_correlation
            def exploratory_correlation(n,edges,tags,seed=0,**kwargs):
                return correlation(n,edges,tags,seed=ENTROPY+case*1000+seed+int(tag=="10"),**kwargs)
            stack.enter_context(patch.object(scaling,"_tag_geometry_correlation",exploratory_correlation))
            corrected={}
            if mode=="cached":
                from bounded_cache import install
                receipt["distance_cache"]=install(stack)
            if mode in ("corrected","cached","gap_only"):
                from verified_relaxation import verified_gap
                stack.enter_context(patch.object(scaling,"_relaxation",verified_gap))
            if mode in ("corrected","cached"):
                from stream_probe import stream_propagate
                def hook(n,edges):
                    legacy,new=stream_propagate(n,edges,identity["seed_words"],legacy_sources=True)
                    corrected["legacy_sources"]=legacy
                    corrected["corrected_propagation"]=new
                    return {}
                stack.enter_context(patch.object(scaling,"propagation",hook))
            for stage in STAGES:
                stats[stage]=dict(seconds=0.,calls=0)
                stack.enter_context(patch.object(scaling,stage,timed(getattr(scaling,stage),stats[stage],stage)))
            job_start=time.perf_counter()
            status=scaling.job(task,generation,tag)
            timing["full_native_job_interface_seconds"]=time.perf_counter()-job_start
            result=scaling.result_path(task,generation,tag)
            read_start=time.perf_counter()
            record=json.loads(result.read_bytes())
            timing["native_json_read_seconds"]=time.perf_counter()-read_start
            if record["source_graph_sha256"]!=source["graph_sha256"] or record["snapshot_sha256"]!=source["snapshot_sha256"]:
                raise ValueError("probe source identity mismatch")
            if mode in ("corrected","cached"):
                if record["propagation"]["sources"] or not corrected:
                    raise ValueError("corrected hook did not replace native propagation")
                record["propagation"]["sources"]=corrected["legacy_sources"]
                record["corrected_propagation"]=corrected["corrected_propagation"]
            # Separate versioned record, never accepted by the native state schema.
            wrapped=dict(schema="D01-R3-FULL-EXPLORATORY",id=receipt["id"],identity=identity,
                         native_compatibility_view=record)
            write_start=time.perf_counter()
            raw_size,compressed_size=atomic_gzip(result_path,wrapped)
            timing["archive_write_seconds"]=time.perf_counter()-write_start
            read_back=time.perf_counter()
            restored=json.loads(gzip.decompress(result_path.read_bytes()))
            if restored!=wrapped:
                raise ValueError("compressed archive readback mismatch")
            timing["archive_verify_seconds"]=time.perf_counter()-read_back
            receipt.update(status="COMPUTED",record_sha256=sha(result_path),raw_bytes=raw_size,
                           compressed_bytes=compressed_size,n=record["n"],m=record["m"],
                           relaxation=record["E6"]["relaxation"],metadata=record["metadata_status"],
                           growing=record["growing_dynamics"]["status"],event=record["event_level_dynamics"]["status"])
    except Exception as error:
        receipt.update(status="FAILED",reason=repr(error),traceback=traceback.format_exc())
    receipt.update(timing=timing,stages=stats,overall_seconds=time.perf_counter()-start,
                   peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    write_json(receipt_path,receipt)
    print(json.dumps({key:receipt.get(key) for key in ("case","tag","mode","status","overall_seconds","peak_kib","reason")}),
          flush=True)
    return receipt


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True)
    p.add_argument("--case",type=int,choices=range(6),required=True)
    p.add_argument("--tag",choices=("base","10"),required=True)
    p.add_argument("--mode",choices=("reference","corrected","cached","gap_only"),required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--generation",type=int,choices=(3,4,5,6,7),default=7)
    args=p.parse_args()
    run(args.root,args.case,args.tag,args.mode,args.output,args.generation)
