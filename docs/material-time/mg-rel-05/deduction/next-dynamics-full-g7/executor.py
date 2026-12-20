"""Independent native-source R3 full-probe executor, no native state writes."""
from collections import Counter
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import argparse
import gzip
import hashlib
import json
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
import uuid
import zlib

import numpy as np
import scipy

from coverage_mapping import HERE,LAB,projection,final_identity
from native import NativeCatalog,canonical,digest,sha,relative_file
import supplement as atomic
from bounded_cache import install
from stream_probe import stream_propagate
from verified_relaxation import verified_gap
import mechanisms as mechanisms
import runner
import scaling

SCHEMA="mgrel05.full-probe.R3-executor-v1"
PREFIX="MG5-PROBE-R3-"
TERMINAL={"COMPUTED","COMPUTED_WITH_HELD"}
STATES=TERMINAL|{"RUNNING","FAILED"}


def code_manifest():
    sources=[HERE/name for name in ("executor.py","coverage_mapping.py","stream_probe.py",
                                    "bounded_cache.py","verified_relaxation.py")]
    sources.extend(LAB/name for name in ("scaling.py","scaling_exact_optimizations.py","runner.py",
                                         "mechanisms.py","campaign.py","models.json"))
    sources.extend([HERE.parent/"next-decision-N-supplement"/name for name in
                    ("native.py","supplement.py","gap_index.py")])
    sources.extend((HERE.parent/"next-decision-N/admissibility.py",
                    HERE.parent/"next-decision-N-correction/corrected.py"))
    return dict(schema=SCHEMA,files={str(p.relative_to(LAB)):sha(p) for p in sources},
                python=list(sys.version_info[:3]),numpy=np.__version__,scipy=scipy.__version__,
                config=dict(gap="N02 numerical index bracket with explicit hold",
                            E5="native seed and unchanged estimators",
                            E7="verified baseline-paired sources, streamed corrected fixed propagation",
                            cache="bounded uniform distances, exact scalar RNG order"))


def original_state(cat,identifier):
    path=cat.root/"state"/(hashlib.sha256(identifier.encode()).hexdigest()+".json")
    if not path.resolve().is_relative_to(cat.root) or path.is_symlink():
        raise ValueError("unsafe native state path")
    if not path.exists():
        return None
    status="CORRUPT"
    try:
        row=json.loads(path.read_bytes())
        if row.get("id")==identifier and row.get("task")==cat.rows[identifier]:
            status=row.get("status","CORRUPT")
    except (OSError,ValueError,TypeError):
        pass
    return dict(status=status,sha256=sha(path))


def source_mapping(task,probe,n,edges,ref,seed):
    words=atomic.source_seed(seed,probe)
    with ExitStack() as stack:
        install(stack)
        ids=atomic.source_ids(n,edges,words)
    return dict(policy="baseline_paired_seeded_uniform",seed_words=words,source_ids=ids,
                baseline_graph_sha256=ref["graph_sha256"],baseline_snapshot_sha256=ref["snapshot_sha256"])


class GroupVerifier:
    """Retain only metadata refs across one verified growth task."""
    def __init__(self,cat,seed):
        self.cat=cat;self.seed=seed;self.growth=None;self.refs={};self.policies={}

    def start(self,growth_id):
        if self.growth is None or self.growth["id"]!=growth_id:
            self.refs.clear();self.policies.clear();self.growth=None
            self.growth=self.cat.verified_growth(growth_id)

    def inputs(self,proposal,*,review_sources):
        self.start(proposal["native_growth_id"])
        refs=[]
        for expected in proposal["expected_graphs"]:
            probe=expected["probe_id"]
            if probe not in self.refs:
                n,edges,_,ref=self.cat.verify_snapshot(probe,self.growth)
                self.refs[probe]=ref
                if review_sources and expected["tag"]=="base":
                    self.policies[expected["generation"]]=source_mapping(None,probe,n,edges,ref,self.seed)
                del edges
            refs.append(self.refs[probe])
        return refs

    def policy(self,proposal):
        g=proposal["generation"]
        if g not in self.policies:
            probe=proposal["native_probe_id"].rsplit(":",1)[0]+":base"
            n,edges,_,ref=self.cat.verify_snapshot(probe,self.growth)
            self.policies[g]=source_mapping(None,probe,n,edges,ref,self.seed)
        return self.policies[g]


def prior_ids(paths):
    result=set()
    for value in paths:
        root=Path(value).resolve()
        header=json.loads((root/"manifest.json").read_bytes())
        if header.get("schema")!=SCHEMA or (root/"manifest.sha256").read_text().strip()!=sha(root/"manifest.json"):
            raise ValueError("invalid prior R3 manifest")
        if header["tasks_sha256"]!=sha(root/"tasks.jsonl"):
            raise ValueError("prior R3 task digest mismatch")
        for line in (root/"tasks.jsonl").read_text().splitlines():
            task=json.loads(line)
            result.add(task["identity"]["native_probe_id"])
    return result


def plan(native_root,workspace,probes,all_verified,seed,max_ready,prior=()):
    if seed<0 or (not probes and not all_verified) or (probes and all_verified):
        raise ValueError("select explicit probes or all verified, with nonnegative seed")
    if len(probes)!=len(set(probes)):
        raise ValueError("duplicate requested probe")
    root=atomic.safe_workspace(workspace,native_root)
    if root.exists():
        raise ValueError("immutable R3 workspace already exists")
    cat=NativeCatalog(native_root)
    proposals,_,release_sha,_=projection()
    known={row["native_probe_id"]:row for row in proposals}
    if not all_verified and not set(probes)<=known.keys():
        raise ValueError("unknown or unadmitted probe ID")
    selected=proposals if all_verified else [known[p] for p in probes]
    selected=sorted(selected,key=lambda p:(p["native_growth_id"],p["generation"],p["tag"]))
    excluded=prior_ids(prior)
    code=code_manifest();revision=digest(code)
    tasks=[];coverage=[];verifier=GroupVerifier(cat,seed)
    for proposal in selected:
        probe=proposal["native_probe_id"]
        row=dict(proposal_id=proposal["proposal_id"],native_probe_id=probe,
                 native_growth_id=proposal["native_growth_id"],final_id=None)
        existing=original_state(cat,probe)
        if probe in excluded:
            row.update(status="PRIOR_FULL_RELEASE")
        elif existing is not None:
            row.update(status="ORIGINAL_STATE_PRESENT",original_state=existing)
        elif max_ready is not None and len(tasks)>=max_ready:
            row.update(status="DEFERRED_PLAN_LIMIT")
        else:
            growth_state=original_state(cat,proposal["native_growth_id"])
            if growth_state is None or growth_state["status"]!="COMPUTED":
                row.update(status="BLOCKED_GROWTH",growth_state=growth_state)
            elif not atomic.resources(next(path for path in (root.parent,*root.parent.parents) if path.exists()))["ok"]:
                row.update(status="DEFERRED_RESOURCES")
            else:
                try:
                    refs=verifier.inputs(proposal,review_sources=True)
                    policy=verifier.policy(proposal)
                    task=final_identity(proposal,refs,policy,revision)
                    if original_state(cat,probe) is not None:
                        raise ValueError("native original state appeared during plan")
                    tasks.append(task)
                    row.update(status="READY",final_id=task["id"],growth_state_sha256=refs[0]["growth_state_sha256"])
                except (ValueError,OSError,KeyError,TypeError,RuntimeError,MemoryError) as error:
                    row.update(status="BLOCKED_SOURCE",reason=repr(error))
        coverage.append(row)
    if len({x["id"] for x in tasks})!=len(tasks):
        raise ValueError("R3 final ID collision")
    tasks_bytes=b"".join(canonical(task)+b"\n" for task in tasks)
    coverage_bytes=b"".join(canonical(row)+b"\n" for row in coverage)
    header=dict(schema=SCHEMA,stage="REVIEWABLE_SEPARATE_FULL_PROBE_CANDIDATE",
                native_root=str(cat.root),native_release_sha256=release_sha,seed=seed,
                code=code,code_sha256=revision,requested=len(selected),ready=len(tasks),
                coverage_counts=dict(Counter(row["status"] for row in coverage)),
                tasks_sha256=hashlib.sha256(tasks_bytes).hexdigest(),
                coverage_sha256=hashlib.sha256(coverage_bytes).hexdigest())
    root.parent.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix=".r3-plan-",dir=root.parent))
    try:
        atomic.atomic_bytes(stage/"tasks.jsonl",tasks_bytes)
        atomic.atomic_bytes(stage/"coverage.jsonl",coverage_bytes)
        atomic.atomic_json(stage/"manifest.json",header)
        atomic.atomic_bytes(stage/"manifest.sha256",(sha(stage/"manifest.json")+"\n").encode())
        for name in ("state","results","attempts","logs"):
            (stage/name).mkdir()
        atomic.sync_directory(stage)
        if root.exists():
            raise ValueError("workspace already exists")
        os.rename(stage,root);atomic.sync_directory(root.parent)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    return dict(header,manifest_sha256=sha(root/"manifest.json"))


def read_manifest(workspace,native_override=None):
    root=Path(workspace).absolute()
    if root.resolve()!=root or root.is_symlink():
        raise ValueError("unsafe R3 workspace")
    for name in ("manifest.json","manifest.sha256","tasks.jsonl","coverage.jsonl"):
        if (root/name).is_symlink():
            raise ValueError("unsafe R3 manifest link")
    header=json.loads((root/"manifest.json").read_bytes())
    manifest_sha=sha(root/"manifest.json")
    if (header["schema"]!=SCHEMA or header["stage"]!="REVIEWABLE_SEPARATE_FULL_PROBE_CANDIDATE"
            or (root/"manifest.sha256").read_text().strip()!=manifest_sha
            or header["tasks_sha256"]!=sha(root/"tasks.jsonl")
            or header["coverage_sha256"]!=sha(root/"coverage.jsonl")
            or header["code"]!=code_manifest() or header["code_sha256"]!=digest(code_manifest())):
        raise ValueError("R3 manifest/code/task checksum mismatch")
    root=atomic.safe_workspace(root,header["native_root"])
    root=atomic.safe_workspace(root,native_override or header["native_root"])
    tasks=[json.loads(line) for line in (root/"tasks.jsonl").read_text().splitlines() if line]
    coverage=[json.loads(line) for line in (root/"coverage.jsonl").read_text().splitlines() if line]
    ids=[task["id"] for task in tasks]
    if (len(ids)!=len(set(ids)) or len(ids)!=header["ready"] or len(coverage)!=header["requested"]
            or len({row["native_probe_id"] for row in coverage})!=len(coverage)
            or header["coverage_counts"]!=dict(Counter(row["status"] for row in coverage))
            or {row["final_id"]:row["native_probe_id"] for row in coverage if row["status"]=="READY"}!=
                {task["id"]:task["identity"]["native_probe_id"] for task in tasks}):
        raise ValueError("R3 task/coverage denominator mismatch")
    for task in tasks:
        identity=task["identity"]
        if (task["id"]!=PREFIX+digest(identity) or identity["release_code_sha256"]!=header["code_sha256"]
                or identity["native_release_sha256"]!=header["native_release_sha256"]):
            raise ValueError("R3 identity binding mismatch")
    cat=NativeCatalog(native_override or header["native_root"])
    if cat.release_hash!=header["native_release_sha256"]:
        raise ValueError("native release changed")
    proposals={row["native_probe_id"]:row for row in projection()[0]}
    return root,header,manifest_sha,tasks,coverage,cat,proposals


def verify_task(cat,task,proposals,seed,*,verifier=None,review_sources=False):
    identity=task["identity"];probe=identity["native_probe_id"]
    proposal=proposals[probe]
    if original_state(cat,probe) is not None:
        raise ValueError("native original probe state present")
    verifier=verifier or GroupVerifier(cat,seed)
    refs=verifier.inputs(proposal,review_sources=review_sources)
    policy=identity["corrected_source_policy"]
    if review_sources and verifier.policy(proposal)!=policy:
        raise ValueError("verified source mapping changed")
    if final_identity(proposal,refs,policy,identity["release_code_sha256"])!=task:
        raise ValueError("native source identity changed")
    return refs,proposal


def paths(root,task):
    identifier=task["id"]
    if identifier!=PREFIX+digest(task["identity"]):
        raise ValueError("invalid R3 identifier")
    state=atomic.safe_directory(root,"state")/(identifier+".json")
    result=atomic.safe_directory(root,"results")/(identifier+".json.gz")
    side=atomic.safe_directory(root,"results")/(identifier+".sha256")
    for path in (state,result,side):
        if path.is_symlink():
            raise ValueError("unsafe R3 result path")
    return state,result,side


def binding(task,manifest_sha):
    return dict(id=task["id"],identity_sha256=digest(task["identity"]),manifest_sha256=manifest_sha,
                release_code_sha256=task["identity"]["release_code_sha256"])


def write_state(root,task,manifest_sha,status,attempt,**kwargs):
    payload=dict(**binding(task,manifest_sha),status=status,attempt_id=attempt,**kwargs)
    atomic.atomic_json(paths(root,task)[0],dict(payload=payload,sha256=digest(payload)))
    return payload


def read_state(root,task,manifest_sha):
    path=paths(root,task)[0]
    if not path.exists():
        return None
    envelope=json.loads(path.read_bytes())
    payload=envelope["payload"]
    if (not isinstance(payload,dict) or envelope["sha256"]!=digest(payload)
            or any(payload.get(k)!=v for k,v in binding(task,manifest_sha).items())
            or payload.get("status") not in STATES or not valid_attempt(payload.get("attempt_id"))):
        raise ValueError("invalid R3 state")
    return payload


def valid_attempt(value):
    return isinstance(value,str) and len(value)==32 and all(ch in "0123456789abcdef" for ch in value)


def validate_result(root,task,manifest_sha):
    _,path,side=paths(root,task)
    if not path.exists() and not side.exists():
        return None
    if not path.is_file() or not side.is_file() or side.read_text().strip()!=sha(path):
        raise ValueError("R3 result checksum missing or changed")
    result=json.loads(gzip.decompress(path.read_bytes()))
    if (not isinstance(result,dict) or result.get("schema")!=SCHEMA or result.get("status") not in TERMINAL
            or not valid_attempt(result.get("attempt_id"))
            or any(result.get(k)!=v for k,v in binding(task,manifest_sha).items())):
        raise ValueError("R3 result identity mismatch")
    identity=task["identity"]
    record=result["native_compatibility_view"]
    source=next(ref for ref in identity["graph_inputs"] if ref["native_probe_id"]==identity["native_probe_id"])
    if (record.get("source_graph_sha256")!=source["graph_sha256"] or record.get("snapshot_sha256")!=source["snapshot_sha256"]
            or record.get("seed_words")!=identity["native_e5_seed_words"] or record.get("status")!="COMPUTED"
            or record.get("n")!=source["n"] or record.get("m")!=source["m"]):
        raise ValueError("R3 result native input mismatch")
    for key in ("return_probability","msd_graph_distance","stationary_weighted","fits","E6","propagation","growing_dynamics"):
        if key not in record:
            raise ValueError("incomplete R3 native-compatible field")
    gap=record["E6"]["relaxation"]
    corrected=record["corrected_propagation"]
    if gap.get("status")=="NUMERIC_INDEX_BRACKET":
        bracket=gap["brackets"][-1]
        if (gap["gap"]<=0 or not bracket["success"] or gap["estimate"]["status"]!="NUMERICALLY_RESOLVED"
                or gap["estimate"]["max_gap_rel_error"]>1e-7
                or not bracket["lower"]<gap["gap"]<bracket["upper"]
                or [x["count"] for x in bracket["lower_counts"]]!=[1,1]
                or len(bracket["upper_counts"])!=2 or not all(x["count"]>=2 for x in bracket["upper_counts"])):
            raise ValueError("invalid numerical gap bracket")
    if corrected.get("status")=="HELD_PROPAGATION":
        e7_ok=False
    else:
        ids={k:v["source_vertex"] for k,v in corrected["sources"].items()}
        if (ids!=identity["corrected_source_policy"]["source_ids"]
                or corrected["seed_words"]!=identity["corrected_source_policy"]["seed_words"]):
            raise ValueError("invalid corrected source identity")
        if corrected.get("times")!=[0.,.25,.5,1.,2.]:
            raise ValueError("invalid corrected time grid")
        for item in corrected["sources"].values():
            if len(item["heat"])!=5 or len(item["wave"])!=6 or len(item["dt_halving"])!=12:
                raise ValueError("incomplete corrected observations")
            for arrival_key in ("heat_probability_arrivals","heat_amplitude_arrivals"):
                for arrival in item[arrival_key]:
                    if arrival["detected"]+arrival["censored"]!=source["n"]:
                        raise ValueError("invalid corrected arrival census")
            for row in item["heat"]:
                check=row["mass_check"]
                if check["expected_mass"]<=0 or not 0<=check["relative_mass_error"]<=1e-10 or not 0<=check["clipped_negative_mass"]/check["expected_mass"]<=1e-12:
                    raise ValueError("invalid corrected mass receipt")
        e7_ok=True
    expected_status="COMPUTED" if gap.get("status")=="NUMERIC_INDEX_BRACKET" and e7_ok else "COMPUTED_WITH_HELD"
    if result["status"]!=expected_status:
        raise ValueError("R3 observable/status mismatch")
    canonical(result)  # Reject nonfinite JSON values.
    return result


def inspect(root,task,manifest_sha,*,active_writer=False):
    errors=[]
    try: state=read_state(root,task,manifest_sha)
    except (ValueError,OSError,KeyError,TypeError): state=None;errors.append("invalid state")
    try: result=validate_result(root,task,manifest_sha)
    except (ValueError,OSError,KeyError,TypeError,EOFError,zlib.error,AttributeError): result=None;errors.append("invalid result")
    if result is not None:
        sha_result=sha(paths(root,task)[1])
        if (state and state["status"]==result["status"] and state.get("result_sha256")==sha_result
                and state.get("attempt_id")==result.get("attempt_id")):
            return dict(status=result["status"],result_sha256=sha_result)
        return dict(status="RECOVERABLE",errors=errors)
    if active_writer and state and state["status"]=="RUNNING":
        return dict(status="RUNNING")
    if errors or (state and state["status"] in TERMINAL):
        return dict(status="CORRUPT",errors=errors)
    if state:
        return dict(status="INTERRUPTED" if state["status"]=="RUNNING" else state["status"],reason=state.get("reason"))
    return dict(status="PENDING")


def archive_records(root,task,*,state_only=False):
    state,result,side=paths(root,task)
    present=[path for path in ((state,) if state_only else (state,result,side)) if path.exists()]
    if not present:
        return
    parent=atomic.safe_directory(root,"attempts")/task["id"]
    if parent.resolve()!=parent or parent.is_symlink():
        raise ValueError("unsafe R3 attempt archive")
    parent.mkdir(exist_ok=True)
    destination=parent/uuid.uuid4().hex;destination.mkdir()
    for path in present:
        os.replace(path,destination/path.name);atomic.sync_directory(path.parent)
    atomic.sync_directory(destination)


def write_result(root,task,manifest_sha,attempt,record,seconds,peak_kib):
    _,path,side=paths(root,task)
    if path.exists() or side.exists():
        raise ValueError("refusing to overwrite retained R3 result")
    gap_ok=record["E6"]["relaxation"].get("status")=="NUMERIC_INDEX_BRACKET"
    e7_ok=record["corrected_propagation"].get("status")!="HELD_PROPAGATION"
    status="COMPUTED" if gap_ok and e7_ok else "COMPUTED_WITH_HELD"
    result=dict(**binding(task,manifest_sha),schema=SCHEMA,status=status,attempt_id=attempt,
                seconds=seconds,peak_kib=peak_kib,native_compatibility_view=record)
    atomic.atomic_bytes(path,gzip.compress(canonical(result)+b"\n",compresslevel=6,mtime=0))
    checksum=sha(path)
    atomic.atomic_bytes(side,(checksum+"\n").encode())
    validate_result(root,task,manifest_sha)
    return status,checksum


def recover(root,task,manifest_sha):
    result=validate_result(root,task,manifest_sha)
    if result is None:
        raise ValueError("no verified R3 result to recover")
    archive_records(root,task,state_only=True)
    write_state(root,task,manifest_sha,result["status"],result["attempt_id"],
                result_sha256=sha(paths(root,task)[1]),recovered=True)


def compute_task(root,cat,task,proposals,seed):
    refs,proposal=verify_task(cat,task,proposals,seed,review_sources=True)
    identity=task["identity"]
    probe=cat.probe(identity["native_probe_id"])
    native_task=mechanisms.Task(**probe["task"])
    g,tag=probe["generation"],probe["tag"]
    if scaling._seed_words(native_task,g,tag)!=identity["native_e5_seed_words"]:
        raise ValueError("native E5 seed changed")
    files={}
    for ref in refs:
        for item in ref["inputs"].values():
            if item["path"] in files and files[item["path"]]!=item:
                raise ValueError("input ref collision")
            files[item["path"]]=item
    with tempfile.TemporaryDirectory(dir=root,prefix=".r3-task-") as temp,ExitStack() as stack:
        temp=Path(temp)
        for relative,item in files.items():
            source=relative_file(cat.root,relative)
            destination=temp/relative;destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source,destination)
            if sha(destination)!=item["sha256"]:
                raise ValueError("verified source changed during copy")
        stack.enter_context(patch.object(runner,"DATA",temp/"data"))
        cache=install(stack)
        corrected={}
        def propagation_hook(n,edges):
            try:
                legacy,new=stream_propagate(n,edges,identity["corrected_source_policy"]["seed_words"],
                                             source_override=identity["corrected_source_policy"]["source_ids"])
                corrected.update(legacy=legacy,observation=new)
            except Exception as error:
                corrected.update(legacy={},observation=dict(status="HELD_PROPAGATION",reason=repr(error)))
            return {}
        def gap_hook(n,edges):
            try:
                return verified_gap(n,edges)
            except Exception as error:
                return dict(status="WITHHELD_INDEX",gap=None,reason=repr(error))
        stack.enter_context(patch.object(scaling,"propagation",propagation_hook))
        stack.enter_context(patch.object(scaling,"_relaxation",gap_hook))
        scaling.job(native_task,g,tag)
        record=json.loads(scaling.result_path(native_task,g,tag).read_bytes())
        record["propagation"]["sources"]=corrected["legacy"]
        record["corrected_propagation"]=corrected["observation"]
        record["corrected_source_policy"]=identity["corrected_source_policy"]
        record["distance_cache"]=cache
    verify_task(cat,task,proposals,seed)
    return record


def worker(workspace,native_root,identifier,attempt,expected):
    atomic.enforce_worker_limits()
    root,header,manifest_sha,tasks,_,cat,proposals=read_manifest(workspace,native_root)
    if manifest_sha!=expected:
        raise ValueError("R3 reviewed manifest SHA mismatch")
    task=next(t for t in tasks if t["id"]==identifier)
    state=read_state(root,task,manifest_sha)
    if state is None or state["status"]!="RUNNING" or state["attempt_id"]!=attempt:
        raise ValueError("worker lacks admitted R3 attempt")
    start=time.perf_counter()
    try:
        record=compute_task(root,cat,task,proposals,header["seed"])
        if digest(code_manifest())!=header["code_sha256"] or sha(root/"manifest.json")!=manifest_sha:
            raise ValueError("R3 code or manifest changed")
        status,checksum=write_result(root,task,manifest_sha,attempt,record,time.perf_counter()-start,
                                     resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        write_state(root,task,manifest_sha,status,attempt,result_sha256=checksum)
    except Exception as error:
        print(traceback.format_exc(),file=sys.stderr,flush=True)
        write_state(root,task,manifest_sha,"FAILED",attempt,reason=repr(error))


def scan(root,manifest_sha,tasks,cat,proposals,seed,*,audit=False,review_sources=False):
    verifier=GroupVerifier(cat,seed)
    rows=[]
    active_writer=False if audit else atomic.writer_active(root)
    for task in tasks:
        result=inspect(root,task,manifest_sha,active_writer=active_writer)
        probe=task["identity"]["native_probe_id"]
        if original_state(cat,probe) is not None:
            result=dict(status="NATIVE_STATE_PRESENT",preserved_result_status=result["status"])
        elif audit:
            try: verify_task(cat,task,proposals,seed,verifier=verifier,review_sources=review_sources)
            except (ValueError,OSError,TypeError,KeyError,RuntimeError,MemoryError) as error:
                result=dict(status="STALE_OR_BLOCKED_SOURCE",reason=repr(error),preserved_result_status=result["status"])
        rows.append(dict(id=task["id"],native_probe_id=probe,**result))
    return rows


def execute(workspace,native_root,stage,expected,limit,budget,timeout):
    atomic.enforce_worker_limits()
    root,header,manifest_sha,tasks,coverage,cat,proposals=read_manifest(workspace,native_root)
    if manifest_sha!=expected:
        raise ValueError("reviewed manifest SHA256 required")
    deadline=time.monotonic()+budget;actions=0
    with atomic.lock(root):
        for task in tasks:
            if actions>=limit or time.monotonic()>=deadline:
                break
            if original_state(cat,task["identity"]["native_probe_id"]) is not None:
                continue
            current=inspect(root,task,manifest_sha)
            if current["status"] in TERMINAL:
                continue
            if current["status"]=="RECOVERABLE" and stage=="resume":
                try:
                    verify_task(cat,task,proposals,header["seed"])
                    recover(root,task,manifest_sha);actions+=1
                except (ValueError,OSError,KeyError,TypeError,RuntimeError):
                    pass
                continue
            if stage=="run" and current["status"]!="PENDING":
                continue
            if not atomic.resources(root)["ok"]:
                break
            archive_records(root,task)
            attempt=uuid.uuid4().hex
            log=atomic.safe_directory(root,"logs")/(task["id"]+"-"+attempt+".log")
            write_state(root,task,manifest_sha,"RUNNING",attempt,log=log.name)
            with log.open("xb") as stream:
                try:
                    proc=subprocess.run([sys.executable,__file__,"_worker","--workspace",str(root),
                                        "--native-root",str(cat.root),"--task-id",task["id"],"--attempt-id",attempt,
                                        "--expected-manifest-sha256",manifest_sha],
                                        stdout=stream,stderr=subprocess.STDOUT,timeout=min(timeout,max(1,deadline-time.monotonic())))
                    if proc.returncode:
                        write_state(root,task,manifest_sha,"FAILED",attempt,reason=f"worker exit {proc.returncode}",log=log.name)
                except subprocess.TimeoutExpired:
                    stream.write(b"TIMEOUT: attempt interrupted\n")
            actions+=1
    rows=scan(root,manifest_sha,tasks,cat,proposals,header["seed"])
    return dict(manifest_sha256=manifest_sha,actions=actions,coverage_counts=header["coverage_counts"],
                result_counts=dict(Counter(row["status"] for row in rows)),rows=rows,
                input_audit=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=("plan","validate","run","status","resume","audit","report","_worker"))
    parser.add_argument("--workspace",required=True)
    parser.add_argument("--native-root")
    parser.add_argument("--probe-id",action="append",default=[])
    parser.add_argument("--all-verified",action="store_true")
    parser.add_argument("--seed",type=int)
    parser.add_argument("--max-ready",type=int)
    parser.add_argument("--prior-manifest",action="append",default=[])
    parser.add_argument("--expected-manifest-sha256")
    parser.add_argument("--task-id")
    parser.add_argument("--attempt-id")
    parser.add_argument("--limit",type=int,default=1)
    parser.add_argument("--budget",type=float,default=600.)
    parser.add_argument("--timeout",type=float,default=600.)
    args=parser.parse_args()
    if args.stage=="plan":
        atomic.enforce_worker_limits()
        if args.native_root is None or args.seed is None or (args.max_ready is not None and args.max_ready<1):
            parser.error("plan requires native root, seed and optional positive max ready")
        result=plan(args.native_root,args.workspace,args.probe_id,args.all_verified,args.seed,args.max_ready,args.prior_manifest)
    elif args.stage=="_worker":
        worker(args.workspace,args.native_root,args.task_id,args.attempt_id,args.expected_manifest_sha256)
        return
    elif args.stage in ("run","resume"):
        if args.limit<1 or args.budget<=0 or args.timeout<=0 or not args.expected_manifest_sha256:
            parser.error("positive resource limits and reviewed manifest SHA256 required")
        result=execute(args.workspace,args.native_root,args.stage,args.expected_manifest_sha256,
                       args.limit,args.budget,args.timeout)
    else:
        root,header,manifest_sha,tasks,coverage,cat,proposals=read_manifest(args.workspace,args.native_root)
        audit=args.stage in ("validate","audit")
        if audit:
            atomic.enforce_worker_limits()
            with atomic.lock(root):
                rows=scan(root,manifest_sha,tasks,cat,proposals,header["seed"],audit=True,
                          review_sources=args.stage=="validate")
        else:
            rows=scan(root,manifest_sha,tasks,cat,proposals,header["seed"])
        result=dict(manifest_sha256=manifest_sha,coverage_counts=header["coverage_counts"],
                    result_counts=dict(Counter(row["status"] for row in rows)),rows=rows,input_audit=audit)
    print(json.dumps(result,indent=2,allow_nan=False))
    if args.stage in ("validate","audit") and any(row["status"] in ("CORRUPT","STALE_OR_BLOCKED_SOURCE","NATIVE_STATE_PRESENT")
                                                 for row in result["rows"]):
        raise SystemExit(2)


if __name__=="__main__":
    main()
