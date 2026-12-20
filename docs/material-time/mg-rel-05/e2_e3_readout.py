"""Read-only E2/E3 pilot readout. Does not schedule or mutate campaign outputs."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

GENERATIONS=tuple(range(3,8))

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read_json(path):
    try: return json.loads(path.read_text())
    except FileNotFoundError: return None
    except (OSError,ValueError) as exc: return {"status":"CORRUPT","error":str(exc)}

def expected_identity(root,q,a,b,t,initial_m=1):
    if a+b==0: return float(root)
    fixed=a/(a+b)
    gap=1.0
    for j in range(t): gap*=1-6*(1-q)*(a+b)/(initial_m+5+5*j)
    return fixed+(root-fixed)*gap

def validate_release(manifest,release):
    value=json.loads(release.read_text()); release_root=release.parent
    found=False; checked=[]
    for item in value.get("ledger_files",[]):
        path=release_root/item["path"]
        actual=sha(path) if path.exists() else None
        status="OK" if actual==item.get("sha256") else "MISMATCH"
        checked.append(dict(path=item["path"],expected=item.get("sha256"),actual=actual,status=status))
        if path.resolve()==manifest.resolve() and status=="OK": found=True
    if not found or any(x["status"]!="OK" for x in checked):
        raise ValueError("release manifest ledger hashes do not validate the requested task manifest")
    return value,checked

def verify_sidecar(task,g,row_path,meta_path):
    import mechanisms as m, runner as r
    native_path=row_path.with_suffix(".npz")
    if not native_path.exists(): return dict(status="MISSING_NATIVE")
    meta=read_json(meta_path); payload=meta_path.with_suffix(".npz")
    if not payload.exists(): return dict(status="MISSING_PAYLOAD")
    with np.load(native_path) as native: edges=np.asarray(native["edges"])
    if meta.get("schema")!="mgrel05.graph-snapshot" or meta.get("schema_version")!=1: return dict(status="INVALID_SCHEMA")
    if meta.get("task_id")!=m.Task(**task).key or int(meta.get("generation",-1))!=g: return dict(status="TASK_MISMATCH")
    if meta.get("graph_sha256")!=m.mg4.run.hash_edges(edges) or int(meta.get("n",-1))!=int(read_json(row_path).get("n",-2)) or int(meta.get("M",-1))!=len(edges): return dict(status="GRAPH_MISMATCH")
    if meta.get("metadata_status")!="COMPLETE": return dict(status=meta.get("metadata_status","BLOCKED"))
    if meta.get("metadata_payload_sha256")!=sha(payload): return dict(status="PAYLOAD_HASH_MISMATCH")
    with np.load(payload) as data: arrays={k:np.asarray(data[k]) for k in data.files}
    for key,value in arrays.items():
        if meta.get(f"{key}_sha256")!=r.array_hash(value): return dict(status="ARRAY_HASH_MISMATCH",array=key)
    if not np.array_equal(arrays.get("edges"),edges): return dict(status="EDGE_ORDER_MISMATCH")
    return dict(status="VERIFIED",arrays=arrays)

def row_readout(task_id,task,g,row_path,meta_path=None):
    row=read_json(row_path)
    if row is None: return dict(task_id=task_id,generation=g,status="MISSING",source=str(row_path))
    if row.get("status")!="COMPUTED":
        return dict(task_id=task_id,generation=g,status=row.get("status","INVALID"),source=str(row_path),row_sha256=sha(row_path))
    local=row.get("local",{}); n=int(row.get("n",0))
    initial=task.get("initial_graph","single_edge")
    n0,m0={"single_edge":(2,1),"path_2":(3,2),"triangle":(3,3)}.get(initial,(2,1))
    t=max(0,(n-n0)//4); M=m0+5*t
    out=dict(task_id=task_id,generation=g,status="COMPUTED",row_sha256=sha(row_path),
      n=n,M=M,active_D_share=local.get("active_D_share"),
      branch_counts=local.get("branch_counts"),cumulative_drift=local.get("cumulative_drift"),
      cumulative_structure_exposure=local.get("cumulative_structure_exposure"),
      frozen_graph_interventions=local.get("frozen_graph_interventions"),
      interface=local.get("interface"))
    if task.get("kernel")=="identity" and task.get("schedule","uniform_edge")=="uniform_edge":
        expected=expected_identity(task.get("root",0),task.get("q",50)/100,task.get("a",25)/100,task.get("b",25)/100,t,m0)
        actual=local.get("identity_exact_mean")
        out["identity_expected"] = expected; out["identity_recorded"] = actual
        out["identity_residual"] = None if actual is None else actual-expected
    else: out["identity_expected_status"]="NOT_APPLICABLE_OR_ASYNC"
    drift=local.get("cumulative_drift") or {}
    out["drift_residual"]=local.get("drift_residual")
    component=(drift.get("copy"),drift.get("normalized_copy"),drift.get("asymmetric_copy_gate"))
    out["copy_component_residual"]=(component[0]-component[1]-component[2]
        if all(isinstance(v,(int,float)) for v in component) else None)
    interface=local.get("interface") or {}
    P=interface.get("positive_mass"); Q=interface.get("negative_mass")
    out["cancellation_denominator_zero"]=(P is not None and Q is not None and P+Q==0)
    if task.get("kernel") in ("shuffle","age_shuffle"):
        sequence_info=row_path.parent/f"sequence-g{g}.json"
        info=read_json(sequence_info)
        if info is None: out["matched_sequence_status"]="MISSING"
        else:
            out["matched_sequence_status"]="AVAILABLE"
            out["matched_sequence_info_sha256"]=sha(sequence_info)
            out["matched_sequence_sha256"]=info.get("sequence_sha256")
            out["matched_block_strata"]=info.get("provenance",{}).get("strata")
            provenance=info.get("provenance",{})
            out["matched_source_task"]=provenance.get("source_task")
            out["matched_source_sha256"]=provenance.get("source_sha256")
            sequence_path=row_path.parent/f"sequence-g{g}.npy"
            if sequence_path.exists():
                events=np.asarray(np.load(sequence_path),dtype=np.uint8)
                actual=hashlib.sha256(events.tobytes()).hexdigest()
                out["matched_sequence_validation"]="VERIFIED" if actual==info.get("sequence_sha256") else "HASH_MISMATCH"
                out["matched_sequence_file_sha256"]=sha(sequence_path)
            else: out["matched_sequence_validation"]="MISSING_PAYLOAD"
    if meta_path and meta_path.exists():
        meta=read_json(meta_path); out["metadata_status"]=meta.get("metadata_status")
        out["metadata_sha256"]=sha(meta_path)
        if meta.get("metadata_status")=="COMPLETE":
            npz=meta_path.with_suffix(".npz")
            out["metadata_payload_status"]="PRESENT" if npz.exists() else "MISSING"
            if npz.exists():
                verified=verify_sidecar(task,g,row_path,meta_path)
                out["metadata_verification_status"]=verified.get("status")
                if verified.get("status")=="VERIFIED":
                    arrays=verified["arrays"]
                    ages=np.asarray(arrays["event_ages"],dtype=int)
                    parents=np.asarray(arrays["event_parent_tags"],dtype=int)
                    children=np.asarray(arrays["events"],dtype=int)
                    out["metadata_payload_sha256"]=sha(npz)
                    bins=np.asarray([int(x).bit_length()-1 for x in ages],dtype=int)
                    out["event_age_strata"]={str(b):dict(count=int(np.sum(bins==b)),
                        parent_tag_sum=int(parents[bins==b].sum()),child_tag_sum=int(children[bins==b].sum()),
                        changed=int(np.count_nonzero(parents[bins==b]!=children[bins==b])))
                        for b in sorted(set(bins.tolist()))}
        else: out["metadata_payload_status"]="BLOCKED_TRANSFER"
    else: out["metadata_status"]="MISSING"
    return out

def select_tasks(manifest):
    entries=[]
    for line in manifest.read_text().splitlines():
        if not line.strip(): continue
        item=json.loads(line)
        experiments=item.get("experiments",[])
        task=item.get("task",{})
        if any(e in ("E2","E3") for e in experiments): entries.append(item)
    return entries

def build_readout(manifest,data_dir,state_dir,release):
    import campaign
    _,release_checks=validate_release(manifest,release)
    campaign.STATE=state_dir
    revision=json.loads(release.read_text())["code_sha256"]
    entries=select_tasks(manifest); tasks=[]; rows=[]
    for item in entries:
        task=item.get("task",{}); key=item["id"].removeprefix("grow:")
        state=campaign.state(item,revision)
        tasks.append(dict(id=item["id"],experiments=item.get("experiments",[]),task=task,kind=item.get("kind"),
                          scheduler_status=state.get("status","CORRUPT"),
                          gmax=item.get("gmax"),planned_generations=[g for g in GENERATIONS if g<=int(item.get("gmax",7))],
                          scope=("shared_baseline" if "E1" in item.get("experiments",[]) else "E2_E3_specific"),
                          scheduler_state_sha256=sha(campaign.state_path(item)) if campaign.state_path(item).exists() else None))
        if item.get("kind")!="growth": continue
        folder=data_dir/key
        for g in GENERATIONS:
            row=folder/f"g{g}-base.json"; meta=folder/f"g{g}-base.meta-v1.json"
            if g>int(item.get("gmax",7)):
                record=dict(task_id=item["id"],generation=g,status="NOT_PLANNED",
                            reason="generation exceeds this task's released gmax")
            elif state.get("status")=="COMPUTED":
                record=row_readout(item["id"],task,g,row,meta)
            elif state.get("status")=="PENDING" and row.exists():
                record=dict(task_id=item["id"],generation=g,status="IN_PROGRESS",source=str(row),
                            reason="partial growth row exists without a validated COMPUTED scheduler state")
            else:
                record=dict(task_id=item["id"],generation=g,status=state.get("status","CORRUPT"),
                            reason=state.get("reason"),scheduler_state_status=state.get("status"))
            record["experiments"]=item.get("experiments",[])
            rows.append(record)
    counts={}
    for row in rows: counts[row["status"]]=counts.get(row["status"],0)+1
    return dict(schema="mgrel05.e2-e3-readout",schema_version=1,task_manifest=str(manifest),
      task_manifest_sha256=sha(manifest),data_dir=str(data_dir),selected_task_count=len(entries),
      release_manifest=str(release),release_manifest_sha256=sha(release),release_ledger_checks=release_checks,
      code_revision=revision,state_dir=str(state_dir),
      missing_pilot_rows_are_not_measurements=True,counts=counts,tasks=tasks,rows=rows)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tasks",type=Path,default=Path(__file__).with_name("tasks.jsonl"))
    p.add_argument("--data-dir",type=Path,default=Path(__file__).with_name("data"))
    p.add_argument("--state-dir",type=Path,default=Path(__file__).with_name("state"))
    p.add_argument("--release",type=Path,default=Path(__file__).with_name("PILOT-RELEASE.json"))
    p.add_argument("--output",type=Path)
    a=p.parse_args(); result=build_readout(a.tasks,a.data_dir,a.state_dir,a.release)
    body=json.dumps(result,sort_keys=True,indent=2)+"\n"
    if a.output: a.output.write_text(body); print(json.dumps({"output":str(a.output),"sha256":sha(a.output),"selected":len(result['tasks'])}))
    else: print(body,end="")
if __name__=="__main__": main()
