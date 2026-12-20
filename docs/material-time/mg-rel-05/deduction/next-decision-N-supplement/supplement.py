"""Development-only E7 supplement for verified native family50 snapshots."""
from pathlib import Path
from contextlib import contextmanager
import argparse
import fcntl
import json
import os
import resource
import shutil
import sys
import tempfile
import time
import traceback
import uuid
from collections import Counter

import numpy as np
import scipy

from native import HERE,LAB,PREFIX,NativeCatalog,canonical,digest,sha

sys.path.insert(0,str(HERE.parent/"next-decision-N-correction"))
from corrected import propagate,uniform_vertex,scaling

SCHEMA="mgrel05.e7-supplement.D01-R2"
CONFIG=dict(times=[.25,.5,1.,2.],kappas=list(scaling.KAPPAS),dts=list(scaling.DT_STEPS),
            source_policy="baseline deterministic central/peripheral; independently seeded uniform, paired IDs",
            purpose="development fixed graph D01-R2; no event or ancestry metrics")
STATE_TERMINAL={"COMPUTED","FAILED","BLOCKED","RUNNING"}


def code_manifest():
    sources=[HERE/"supplement.py",HERE/"native.py",HERE.parent/"next-decision-N-correction/corrected.py"]
    sources.extend(LAB/name for name in ("scaling.py","campaign.py","mechanisms.py","runner.py"))
    return dict(files=[dict(path=str(path.relative_to(LAB)),sha256=sha(path)) for path in sources],
                python=list(sys.version_info[:3]),numpy=np.__version__,scipy=scipy.__version__)


def sync_directory(path):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic_bytes(path,data):
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("unsafe supplement output path")
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=".tmp-",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp,path)
        sync_directory(path.parent)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def atomic_json(path,value):
    atomic_bytes(path,canonical(value)+b"\n")


def safe_workspace(path,native_root):
    path=Path(path).absolute()
    if path.is_symlink() or path.resolve()!=path:
        raise ValueError("supplement workspace path may not use symlinks or traversal")
    for excluded in (Path(native_root).resolve(),LAB.resolve()):
        if path.is_relative_to(excluded) or excluded.is_relative_to(path):
            raise ValueError("supplement workspace must be independent of native inputs")
    return path


def safe_directory(root,name):
    target=root/name
    if target.is_symlink() or target.resolve()!=target:
        raise ValueError("unsafe supplement directory")
    if target.exists() and not target.is_dir():
        raise ValueError("supplement directory is not a directory")
    return target


def source_seed(seed,probe):
    # The native task (minus tag) fixes source selection across base and 10.
    import hashlib
    label=probe.rsplit(":",1)[0].encode("utf-8")
    words=np.frombuffer(hashlib.sha256(label).digest(),dtype="<u4")
    return [int(seed),*map(int,words)]


def source_ids(n,edges,words):
    sources,rank=scaling._source_vectors(n,edges)
    ids={key:int(vec.argmax()) for key,vec in sources.items()}
    ids["uniform"]=uniform_vertex(n,words)
    return ids


def make_task(cat,probe,seed,revision):
    n,edges,_,ref=cat.verify_snapshot(probe)
    baseline=probe.rsplit(":",1)[0]+":base"
    if baseline==probe:
        baseline_ref=ref
        base_edges=edges
    else:
        bn,base_edges,_,baseline_ref=cat.verify_snapshot(baseline)
        if bn!=n:
            raise ValueError("paired source vertex count mismatch")
    words=source_seed(seed,probe)
    ids=source_ids(n,base_edges,words)
    identity=dict(schema=SCHEMA,native=ref,source_reference=baseline_ref,
                  seed_words=words,source_ids=ids,config=CONFIG,code_sha256=revision,
                  seed=int(seed))
    return dict(id=PREFIX+digest(identity),identity=identity)


def plan(native_root,workspace,probes,seed):
    if seed<0 or not probes or len(set(probes))!=len(probes):
        raise ValueError("nonnegative seed and distinct explicit probe IDs required")
    root=safe_workspace(workspace,native_root)
    cat=NativeCatalog(native_root)
    # Reject any unknown/unreleased ID before opening a graph.
    for probe in probes:
        cat.probe(probe)
    code=code_manifest()
    revision=digest(code)
    tasks=[make_task(cat,probe,seed,revision) for probe in sorted(probes)]
    payload=b"".join(canonical(task)+b"\n" for task in tasks)
    import hashlib
    header=dict(schema=SCHEMA,stage="DEVELOPMENT_ONLY",native_root=str(cat.root),
                native_release_sha256=cat.release_hash,config=CONFIG,code=code,
                code_sha256=revision,seed=int(seed),task_count=len(tasks),
                task_sha256=hashlib.sha256(payload).hexdigest(),
                ids=[task["id"] for task in tasks])
    if root.exists():
        manifest,existing,_=read_manifest(root)
        if manifest!=header or existing!=tasks:
            raise ValueError("existing immutable supplement differs from requested plan")
        return header
    root.parent.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix=".e7-plan-",dir=root.parent))
    try:
        atomic_bytes(stage/"tasks.jsonl",payload)
        atomic_json(stage/"manifest.json",header)
        atomic_bytes(stage/"manifest.sha256",(sha(stage/"manifest.json")+"\n").encode())
        for directory in ("state","results","attempts","logs"):
            (stage/directory).mkdir()
        sync_directory(stage)
        # Refuse replacing an existing plan or writing into native paths.
        if root.exists():
            raise ValueError("another planner already created the workspace")
        os.rename(stage,root)
        sync_directory(root.parent)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    return header


def read_manifest(root):
    root=Path(root).absolute()
    if root.resolve()!=root or root.is_symlink() or not root.is_dir():
        raise ValueError("invalid supplement workspace")
    for filename in ("manifest.json","manifest.sha256","tasks.jsonl"):
        if (root/filename).is_symlink():
            raise ValueError("unsafe manifest link")
    header=json.loads((root/"manifest.json").read_bytes())
    if not isinstance(header,dict):
        raise ValueError("invalid manifest object")
    header_sha=sha(root/"manifest.json")
    if (root/"manifest.sha256").read_text().strip()!=header_sha:
        raise ValueError("supplement manifest checksum mismatch")
    if (header.get("schema")!=SCHEMA or header.get("stage")!="DEVELOPMENT_ONLY"
            or header.get("config")!=CONFIG or header.get("task_sha256")!=sha(root/"tasks.jsonl")
            or header.get("code")!=code_manifest() or header.get("code_sha256")!=digest(code_manifest())):
        raise ValueError("supplement code/config/task manifest mismatch")
    tasks=[json.loads(line) for line in (root/"tasks.jsonl").read_text().splitlines() if line]
    ids=[task["id"] for task in tasks]
    if ids!=header.get("ids") or len(ids)!=len(set(ids)) or len(ids)!=header.get("task_count") or not tasks:
        raise ValueError("supplement task index mismatch")
    for task in tasks:
        identity=task["identity"]
        if (task["id"]!=PREFIX+digest(identity) or identity.get("schema")!=SCHEMA
                or identity.get("config")!=CONFIG or identity.get("code_sha256")!=header["code_sha256"]
                or identity.get("seed")!=header["seed"]
                or identity["native"]["native_release_sha256"]!=header["native_release_sha256"]):
            raise ValueError("supplement task identity mismatch")
    return header,tasks,header_sha


def checked_catalog(root,native_override=None):
    header,tasks,manifest_sha=read_manifest(root)
    native_root=native_override or header["native_root"]
    root=safe_workspace(root,native_root)
    # Also refuse a relocated manifest accidentally writing to the original native root.
    safe_workspace(root,header["native_root"])
    cat=NativeCatalog(native_root)
    if cat.release_hash!=header["native_release_sha256"]:
        raise ValueError("supplement native release hash mismatch")
    return header,tasks,manifest_sha,cat


def verify_input(cat,task,*,review_sources=False):
    identity=task["identity"]
    probe=identity["native"]["native_probe_id"]
    n,edges,_,ref=cat.verify_snapshot(probe)
    baseline=probe.rsplit(":",1)[0]+":base"
    reference=identity["source_reference"]
    if baseline==probe:
        baseline_ref=ref
        baseline_edges=edges
    else:
        bn,baseline_edges,_,baseline_ref=cat.verify_snapshot(baseline)
        if bn!=n:
            raise ValueError("source reference size mismatch")
    if ref!=identity["native"] or baseline_ref!=reference:
        raise ValueError("supplement snapshot provenance changed")
    words=source_seed(identity["seed"],probe)
    ids=identity["source_ids"]
    if (words!=identity["seed_words"] or set(ids)!={"uniform","central","peripheral"}
            or any(not isinstance(value,int) or not 0<=value<n for value in ids.values())
            or ids["uniform"]!=uniform_vertex(n,words)):
        raise ValueError("supplement source mapping mismatch")
    if review_sources and ids!=source_ids(n,baseline_edges,words):
        raise ValueError("source selection differs from frozen baseline")
    return n,edges


@contextmanager
def lock(root):
    path=root/".writer.lock"
    if path.is_symlink():
        raise ValueError("unsafe lock path")
    with path.open("a+b") as stream:
        try:
            fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError("supplement writer already active") from exc
        try:
            yield
        finally:
            fcntl.flock(stream,fcntl.LOCK_UN)


def locations(root,task):
    identifier=task["id"]
    if identifier!=PREFIX+digest(task["identity"]):
        raise ValueError("invalid task identifier")
    result=safe_directory(root,"results")/(identifier+".json")
    state=safe_directory(root,"state")/(identifier+".json")
    checksum=result.with_suffix(".sha256")
    for path in (result,state,checksum):
        if path.is_symlink():
            raise ValueError("unsafe task file symlink")
    return state,result,checksum


def binding(task,manifest_sha):
    return dict(id=task["id"],identity_sha256=digest(task["identity"]),manifest_sha256=manifest_sha,
                code_sha256=task["identity"]["code_sha256"])


def validate_result(root,task,manifest_sha):
    _,result,checksum=locations(root,task)
    if not result.exists() and not checksum.exists():
        return None
    if not result.is_file() or not checksum.is_file() or checksum.read_text().strip()!=sha(result):
        raise ValueError("result checksum missing or mismatched")
    payload=json.loads(result.read_bytes())
    if not isinstance(payload,dict):
        raise ValueError("invalid result object")
    canonical(payload)  # Reject nonfinite JSON values.
    if any(payload.get(k)!=v for k,v in binding(task,manifest_sha).items()):
        raise ValueError("result provenance mismatch")
    attempt=payload.get("attempt_id")
    if not isinstance(attempt,str) or len(attempt)!=32 or any(ch not in "0123456789abcdef" for ch in attempt):
        raise ValueError("invalid result attempt ID")
    observation=payload.get("observation",{})
    ids={name:value.get("source_vertex") for name,value in observation.get("sources",{}).items()}
    if (payload.get("status")!="COMPUTED" or observation.get("schema")!="D01-R1-scratch"
            or ids!=task["identity"]["source_ids"]
            or observation.get("seed_words")!=task["identity"]["seed_words"]
            or observation.get("times")!=[0.,*task["identity"]["config"]["times"]]):
        raise ValueError("result observation header mismatch")
    for source in observation["sources"].values():
        if len(source.get("heat",[]))!=len(observation["times"]):
            raise ValueError("incomplete heat output")
        for time_value,heat in zip(observation["times"],source["heat"]):
            mass=heat["mass_check"]
            if (heat["time"]!=time_value or mass["expected_mass"]<=0
                    or not 0<=mass["relative_mass_error"]<=1e-10
                    or not 0<=mass["clipped_negative_mass"]/mass["expected_mass"]<=1e-12
                    or "probability_mass" not in heat or "squared_field" not in heat):
                raise ValueError("invalid heat mass receipt")
        for key in ("heat_amplitude_arrivals","heat_probability_arrivals"):
            for arrival in source[key]:
                if arrival["detected"]+arrival["censored"]!=task["identity"]["native"]["n"]:
                    raise ValueError("invalid heat arrival census")
        waves=source.get("wave",[])
        expected={(float(k),float(dt)) for k in CONFIG["kappas"] for dt in CONFIG["dts"]}
        if len(waves)!=len(expected) or {(float(w["kappa"]),float(w["dt"])) for w in waves}!=expected:
            raise ValueError("incomplete wave output")
        if any(len(w["rows"])!=len(observation["times"]) for w in waves):
            raise ValueError("incomplete wave time grid")
    return payload


def state_payload(root,task,manifest_sha,status,attempt,**kwargs):
    state,_,_=locations(root,task)
    payload=dict(**binding(task,manifest_sha),status=status,attempt_id=attempt,**kwargs)
    atomic_json(state,dict(payload=payload,sha256=digest(payload)))
    return payload


def validate_state(root,task,manifest_sha):
    state,_,_=locations(root,task)
    if not state.exists():
        return None
    envelope=json.loads(state.read_bytes())
    payload=envelope["payload"]
    if not isinstance(payload,dict):
        raise ValueError("invalid state object")
    if (envelope.get("sha256")!=digest(payload)
            or any(payload.get(k)!=v for k,v in binding(task,manifest_sha).items())
            or payload.get("status") not in STATE_TERMINAL):
        raise ValueError("state checksum or header mismatch")
    return payload


def inspect_state(root,task,manifest_sha,*,active_writer=False):
    errors=[]
    try:
        state=validate_state(root,task,manifest_sha)
    except (ValueError,OSError,KeyError,TypeError) as error:
        state=None
        errors.append(repr(error))
    try:
        result=validate_result(root,task,manifest_sha)
    except (ValueError,OSError,KeyError,TypeError) as error:
        result=None
        errors.append(repr(error))
    if result is not None:
        _,path,_=locations(root,task)
        actual_sha=sha(path)
        if (state and state["status"]=="COMPUTED" and state.get("result_sha256")==actual_sha
                and state.get("attempt_id")==result.get("attempt_id")):
            return dict(status="COMPUTED",result_sha256=actual_sha)
        return dict(status="RECOVERABLE",reason="verified result without matching state commit",errors=errors)
    if active_writer and state and state["status"]=="RUNNING":
        return dict(status="RUNNING")
    if errors or (state and state["status"]=="COMPUTED"):
        return dict(status="CORRUPT",errors=errors or ["computed state has no verified result"])
    if state:
        return dict(status="INTERRUPTED" if state["status"]=="RUNNING" else state["status"],
                    reason=state.get("reason"))
    return dict(status="PENDING")


def archive_records(root,task,*,state_only=False):
    state,result,checksum=locations(root,task)
    paths=(state,) if state_only else (state,result,checksum)
    existing=[p for p in paths if p.exists()]
    if not existing:
        return
    parent=safe_directory(root,"attempts")/task["id"]
    if parent.is_symlink() or parent.resolve()!=parent:
        raise ValueError("unsafe attempt archive")
    parent.mkdir(exist_ok=True)
    archive=parent/uuid.uuid4().hex
    archive.mkdir(exist_ok=False)
    for path in existing:
        os.replace(path,archive/path.name)
        sync_directory(path.parent)
    sync_directory(archive)


def write_log(root,task,attempt,value):
    logs=safe_directory(root,"logs")
    path=logs/(task["id"]+"-"+attempt+".log")
    if path.is_symlink():
        raise ValueError("unsafe log link")
    with path.open("ab") as stream:
        stream.write(canonical(value)+b"\n")
        stream.flush()
        os.fsync(stream.fileno())


def write_result(root,task,manifest_sha,attempt,observation,seconds,peak_kib):
    _,result,checksum=locations(root,task)
    if result.exists() or checksum.exists():
        raise ValueError("refusing to overwrite retained result")
    value=dict(**binding(task,manifest_sha),status="COMPUTED",attempt_id=attempt,
               seconds=seconds,peak_kib=peak_kib,observation=observation)
    atomic_json(result,value)
    result_sha=sha(result)
    atomic_bytes(checksum,(result_sha+"\n").encode())
    return result_sha


def recover(root,task,manifest_sha):
    result=validate_result(root,task,manifest_sha)
    if result is None:
        raise ValueError("no verified result to recover")
    archive_records(root,task,state_only=True)
    _,path,_=locations(root,task)
    write_log(root,task,result["attempt_id"],dict(event="STATE_RECOVERED",result_sha256=sha(path)))
    state_payload(root,task,manifest_sha,"COMPUTED",result["attempt_id"],result_sha256=sha(path),recovered=True)


def resources(root):
    memory=int(next(line.split()[1] for line in Path("/proc/meminfo").read_text().splitlines()
                    if line.startswith("MemAvailable:")))*1024
    load=float(Path("/proc/loadavg").read_text().split()[0])
    cpu=os.cpu_count()
    disk=shutil.disk_usage(root).free
    return dict(memory=memory,load=load,cpus=cpu,disk=disk,
                ok=(memory>=7*1024**3 and cpu is not None and cpu-load>=4 and disk>=15*1024**3))


def enforce_worker_limits():
    limit=resource.getrlimit(resource.RLIMIT_AS)[0]
    if limit<0 or limit>3*1024**3 or os.nice(0)<10:
        raise RuntimeError("3 GiB VM cap and nice at least 10 required")
    if any(os.environ.get(key)!="1" for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")):
        raise RuntimeError("one BLAS thread required")


def run_task(root,cat,task,manifest_sha):
    # Validate immediately before computing, independent of prior status.
    n,edges=verify_input(cat,task,review_sources=True)
    archive_records(root,task)
    attempt=uuid.uuid4().hex
    state_payload(root,task,manifest_sha,"RUNNING",attempt)
    write_log(root,task,attempt,dict(event="START",headroom=resources(root)))
    start=time.perf_counter()
    try:
        ident=task["identity"]
        observation,_=propagate(n,edges,ident["seed_words"],source_override=ident["source_ids"])
        observation["source_reference_graph_sha256"]=ident["source_reference"]["graph_sha256"]
        observation["supplement_source_policy"]=CONFIG["source_policy"]
        seconds=time.perf_counter()-start
        # A changed immutable input cannot become a new verified result.
        verify_input(cat,task)
        if digest(code_manifest())!=ident["code_sha256"] or sha(root/"manifest.json")!=manifest_sha:
            raise ValueError("supplement revision changed during calculation")
        result_sha=write_result(root,task,manifest_sha,attempt,observation,seconds,
                                resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        validate_result(root,task,manifest_sha)
        write_log(root,task,attempt,dict(event="RESULT_COMMITTED",result_sha256=result_sha))
        state_payload(root,task,manifest_sha,"COMPUTED",attempt,result_sha256=result_sha)
    except Exception as error:
        write_log(root,task,attempt,dict(event="ERROR",reason=repr(error),traceback=traceback.format_exc()))
        state_payload(root,task,manifest_sha,"FAILED",attempt,reason=repr(error))


def writer_active(root):
    path=root/".writer.lock"
    if not path.exists():
        return False
    if path.is_symlink():
        raise ValueError("unsafe lock path")
    with path.open("rb") as stream:
        try:
            fcntl.flock(stream,fcntl.LOCK_SH|fcntl.LOCK_NB)
            fcntl.flock(stream,fcntl.LOCK_UN)
            return False
        except BlockingIOError:
            return True


def scan(root,cat,tasks,manifest_sha,review_sources=False,active_writer=None):
    rows=[]
    if active_writer is None:
        active_writer=writer_active(root)
    for task in tasks:
        try:
            verify_input(cat,task,review_sources=review_sources)
            state=inspect_state(root,task,manifest_sha,active_writer=active_writer)
        except (ValueError,OSError,KeyError,TypeError) as error:
            state=dict(status="STALE_OR_BLOCKED_INPUT",reason=repr(error))
        rows.append(dict(id=task["id"],native_probe_id=task["identity"]["native"]["native_probe_id"],**state))
    return rows


def execute(root,native_override,stage,limit,budget):
    enforce_worker_limits()
    root=Path(root).absolute()
    _,tasks,manifest_sha,cat=checked_catalog(root,native_override)
    deadline=time.monotonic()+budget
    actions=0
    with lock(root):
        for task in tasks:
            if actions>=limit or time.monotonic()>=deadline:
                break
            try:
                verify_input(cat,task)
                state=inspect_state(root,task,manifest_sha)
            except (ValueError,OSError,KeyError,TypeError):
                continue
            if state["status"]=="COMPUTED":
                continue
            if state["status"]=="RECOVERABLE" and stage=="resume":
                recover(root,task,manifest_sha)
                actions+=1
                continue
            if stage=="run" and state["status"]!="PENDING":
                continue
            if not resources(root)["ok"]:
                break
            try:
                run_task(root,cat,task,manifest_sha)
                actions+=1
            except (ValueError,OSError,KeyError,TypeError):
                # A changed source is reported by the final scan; continue independent rows.
                continue
    rows=scan(root,cat,tasks,manifest_sha)
    return dict(actions=actions,rows=rows,counts=dict(Counter(row["status"] for row in rows)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=("plan","validate","run","status","resume","audit","report"))
    parser.add_argument("--workspace",required=True)
    parser.add_argument("--native-root")
    parser.add_argument("--probe-id",action="append",default=[])
    parser.add_argument("--seed",type=int)
    parser.add_argument("--limit",type=int,default=1)
    parser.add_argument("--budget",type=float,default=60.)
    args=parser.parse_args()
    root=Path(args.workspace).absolute()
    if args.stage=="plan":
        if args.native_root is None or args.seed is None:
            parser.error("plan requires --native-root and --seed")
        result=plan(args.native_root,root,args.probe_id,args.seed)
    elif args.stage in ("run","resume"):
        if args.limit<1 or args.budget<=0:
            parser.error("positive limit and budget required")
        result=execute(root,args.native_root,args.stage,args.limit,args.budget)
    else:
        _,tasks,manifest_sha,cat=checked_catalog(root,args.native_root)
        if args.stage=="audit":
            with lock(root):
                rows=scan(root,cat,tasks,manifest_sha,active_writer=False)
        else:
            rows=scan(root,cat,tasks,manifest_sha,review_sources=args.stage=="validate")
        result=dict(manifest_sha256=manifest_sha,rows=rows,counts=dict(Counter(row["status"] for row in rows)))
    print(json.dumps(result,indent=2,allow_nan=False))
    bad={"CORRUPT","STALE_OR_BLOCKED_INPUT"}
    if args.stage=="audit":
        bad.update(("RECOVERABLE","INTERRUPTED"))
    if args.stage in ("validate","audit") and any(row["status"] in bad for row in result["rows"]):
        raise SystemExit(2)


if __name__=="__main__":
    main()
