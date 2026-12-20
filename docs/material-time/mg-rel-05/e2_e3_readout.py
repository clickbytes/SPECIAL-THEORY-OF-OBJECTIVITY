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
    if task.get("kernel") in ("shuffle","age_shuffle"):
        sequence_info=row_path.parent/f"sequence-g{g}.json"
        info=read_json(sequence_info)
        if info is None: out["matched_sequence_status"]="MISSING"
        else:
            out["matched_sequence_status"]="AVAILABLE"
            out["matched_sequence_info_sha256"]=sha(sequence_info)
            out["matched_sequence_sha256"]=info.get("sequence_sha256")
            out["matched_block_strata"]=info.get("provenance",{}).get("strata")
    if meta_path and meta_path.exists():
        meta=read_json(meta_path); out["metadata_status"]=meta.get("metadata_status")
        out["metadata_sha256"]=sha(meta_path)
        if meta.get("metadata_status")=="COMPLETE":
            npz=meta_path.with_suffix(".npz")
            out["metadata_payload_status"]="PRESENT" if npz.exists() else "MISSING"
            if npz.exists():
                out["metadata_payload_sha256"]=sha(npz)
                with np.load(npz) as data:
                    ages=np.asarray(data["event_ages"],dtype=int)
                    parents=np.asarray(data["event_parent_tags"],dtype=int)
                    children=np.asarray(data["events"],dtype=int)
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
    campaign.STATE=state_dir
    revision=json.loads(release.read_text())["code_sha256"]
    entries=select_tasks(manifest); tasks=[]; rows=[]
    for item in entries:
        task=item.get("task",{}); key=item["id"].removeprefix("grow:")
        state=campaign.state(item,revision)
        tasks.append(dict(id=item["id"],experiments=item.get("experiments",[]),task=task,kind=item.get("kind"),
                          scheduler_status=state.get("status","CORRUPT"),
                          scheduler_state_sha256=sha(campaign.state_path(item)) if campaign.state_path(item).exists() else None))
        if item.get("kind")!="growth": continue
        folder=data_dir/key
        for g in GENERATIONS:
            row=folder/f"g{g}-base.json"; meta=folder/f"g{g}-base.meta-v1.json"
            if state.get("status")=="COMPUTED":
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
      release_manifest=str(release),release_manifest_sha256=sha(release),code_revision=revision,state_dir=str(state_dir),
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
