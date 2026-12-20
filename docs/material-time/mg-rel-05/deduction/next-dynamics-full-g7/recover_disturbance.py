"""Seal already completed g3–g7 disturbance artifacts after g8 loop typo."""
from pathlib import Path
from unittest.mock import patch
import argparse
import json
import time
import numpy as np
from fixture import safe_root,task_for,validate_current,entries,write_json
from native import sha
import runner
import scaling


def recover(root,case,evidence):
    root=safe_root(root);case_root=root/f"case{case}"
    task=task_for(case);folder=case_root/"data"/task.key
    manifest_path=case_root/"disturbance-manifest.json"
    if manifest_path.exists():
        raise ValueError("refusing to overwrite disturbance manifest")
    base_manifest=case_root/"base-manifest.json"
    base=json.loads(base_manifest.read_bytes())
    for item in base["files"]:
        if sha(folder/item["path"])!=item["sha256"]:
            raise ValueError("original base artifact changed")
    log=Path(evidence)/"logs"/f"fixture-case{case}-10.log"
    if not log.is_file() or "g8-base.json" not in log.read_text():
        raise ValueError("missing explicit original post-g7 failure")
    records=[];start=time.perf_counter()
    with patch.object(runner,"DATA",case_root/"data"):
        for g in range(3,8):
            n,e,d,_=validate_current(task,g,"base")
            nn,ee,dd,meta=validate_current(task,g,"10")
            row=scaling._graph(task,g,"10")[2]
            base_row=scaling._graph(task,g,"base")[2]
            if (n!=nn or not np.array_equal(d,dd) or
                    meta["metadata"]["source_snapshot_sha256"]!=base_row["snapshot_sha256"]
                    or not row["perturbation"]["final"]["reached"]):
                raise ValueError("disturbance source/degree or target mismatch")
            records.append(dict(g=g,tag="10",n=nn,m=len(ee),graph_sha256=row["graph_sha256"],
                                snapshot_sha256=row["snapshot_sha256"],
                                event_index=meta["metadata"]["event_index"],metadata_status="BLOCKED_TRANSFER",
                                perturbation=row["perturbation"]))
    files=[entry for entry in entries(folder) if "-10" in entry["path"]]
    result=dict(case=case,status="RECOVERED_COMPLETE_G3_G7",base_manifest_sha256=sha(base_manifest),
                snapshots=records,files=files,original_failure_log_sha256=sha(log),
                recovery_verify_seconds=time.perf_counter()-start,
                reason="Original disturbance loop completed and verified g3–g7, then erroneously attempted absent g8. No graph regenerated or overwritten.")
    write_json(manifest_path,result)
    print(case,result["status"],len(records))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True);p.add_argument("--case",type=int,choices=(0,1),required=True)
    p.add_argument("--evidence",required=True)
    a=p.parse_args();recover(a.root,a.case,a.evidence)
