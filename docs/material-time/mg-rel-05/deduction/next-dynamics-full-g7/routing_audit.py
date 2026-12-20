"""Read-only global routing and closed-source receipt verification."""
import argparse
from collections import Counter
import json
from pathlib import Path

from native import canonical,digest,sha
from executor import PREFIX,SCHEMA


def routing(manifests):
    seen={};details=[]
    for root in map(Path,manifests):
        header=json.loads((root/"manifest.json").read_bytes())
        h=sha(root/"manifest.json")
        if (header["schema"]!=SCHEMA or (root/"manifest.sha256").read_text().strip()!=h
                or header["tasks_sha256"]!=sha(root/"tasks.jsonl")
                or header["coverage_sha256"]!=sha(root/"coverage.jsonl")
                or digest(header["code"])!=header["code_sha256"]):
            raise ValueError(f"manifest integrity failure: {root}")
        tasks=[json.loads(line) for line in (root/"tasks.jsonl").read_text().splitlines()]
        coverage=[json.loads(line) for line in (root/"coverage.jsonl").read_text().splitlines()]
        if (len(tasks)!=header["ready"] or len(coverage)!=header["requested"]
                or dict(Counter(c["status"] for c in coverage))!=header["coverage_counts"]):
            raise ValueError("coverage denominator mismatch")
        if {c["final_id"]:c["native_probe_id"] for c in coverage if c["status"]=="READY"}!={
            t["id"]:t["identity"]["native_probe_id"] for t in tasks}:
            raise ValueError("task coverage ID mismatch")
        for task in tasks:
            identity=task["identity"]
            if (task["id"]!=PREFIX+digest(identity)
                    or identity["release_code_sha256"]!=header["code_sha256"]):
                raise ValueError("identity mismatch")
            probe=identity["native_probe_id"]
            if probe in seen:
                raise ValueError(f"global R3 routing collision: {probe}")
            seen[probe]=dict(manifest_sha256=h,task_id=task["id"])
        details.append(dict(root=str(root),manifest_sha256=h,assigned=len(tasks)))
    return dict(manifests=details,assigned=len(seen),routes=seen)


def source_receipt(path):
    receipt=json.loads(Path(path).read_bytes())
    root=Path(receipt["native_root"])
    snapshot=Path(receipt["source_path"])
    for row in receipt["files"]:
        for folder in (root,snapshot):
            p=folder/row["path"]
            if (not p.resolve().is_relative_to(folder.resolve())
                    or sha(p)!=row["sha256"] or p.stat().st_size!=row["size"]):
                raise ValueError("closed or live source mismatch")
    for row in receipt["original_states"]:
        if (root/row["path"]).exists() or (snapshot/row["path"]).exists():
            raise ValueError("original native probe state appeared")
    return dict(commit=receipt["commit"],verified_files=len(receipt["files"]),
                absent_original_states=len(receipt["original_states"]))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",action="append",default=[])
    p.add_argument("--source-receipt",action="append",default=[])
    a=p.parse_args()
    print(json.dumps(dict(routing=routing(a.manifest),sources=[source_receipt(x) for x in a.source_receipt]),indent=2))
