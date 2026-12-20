"""Plan disjoint low-generation R3 batches from one audited closed commit."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from archive_source import BASE,extract
from coverage_mapping import projection
from executor import plan,prior_ids
from routing_audit import routing,source_receipt


def prepare(repo,revision,destination,prior,seed,count,batches):
    repo=Path(repo).resolve()
    root=Path(destination).resolve()
    revision=subprocess.check_output(["git","-C",str(repo),"rev-parse",revision+"^{commit}"],text=True).strip()
    state_paths=set(subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","--name-only",revision,"--",BASE+"/state"],text=True).splitlines())
    proposed=[p for p in projection()[0] if p["initial_graph"]=="single_edge" and p["generation"] in (3,4)
        and BASE+"/state/"+hashlib.sha256(p["native_growth_id"].encode()).hexdigest()+".json" in state_paths]
    if len(proposed)!=4*count or len({p["native_growth_id"] for p in proposed})!=count:
        raise ValueError(f"closed metadata census differs: {len(proposed)} probes")
    probes=sorted(p["native_probe_id"] for p in proposed)
    excluded=prior_ids(prior)
    pending=[p for p in probes if p not in excluded]
    if not pending or len(pending)%batches:
        raise ValueError("requested batch count must divide pending routes")
    root.mkdir(exist_ok=False,parents=True)
    receipt=extract(repo,revision,root/"source",probes)
    receipt_path=root/"source-receipt.json"
    receipt_path.write_text(json.dumps(receipt,indent=2)+"\n")
    width=len(pending)//batches
    receipts=[]
    workspaces=list(prior)
    for i in range(batches):
        workspace=root/f"batch-{i+1}"
        selected=pending[i*width:(i+1)*width]
        result=plan(root/"source",workspace,selected,False,seed,None,workspaces)
        if result["ready"]!=width or result["coverage_counts"]!={"READY":width}:
            raise ValueError("batch not fully verified")
        receipts.append(dict(workspace=str(workspace),manifest_sha256=result["manifest_sha256"],ready=width))
        workspaces.append(workspace)
    report=dict(commit=revision,growth_inputs=count,native_probes=len(probes),prior_routes=len(set(probes)&excluded),
                pending=len(pending),batches=receipts,routing=routing(workspaces),source=source_receipt(receipt_path))
    (root/"tranche.json").write_text(json.dumps(report,indent=2)+"\n")
    return report


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",required=True)
    p.add_argument("--commit",required=True)
    p.add_argument("--destination",required=True)
    p.add_argument("--prior-manifest",action="append",default=[])
    p.add_argument("--seed",type=int,required=True)
    p.add_argument("--growth-count",type=int,required=True)
    p.add_argument("--batches",type=int,required=True)
    a=p.parse_args()
    print(json.dumps(prepare(a.repo,a.commit,a.destination,a.prior_manifest,a.seed,a.growth_count,a.batches),indent=2))
