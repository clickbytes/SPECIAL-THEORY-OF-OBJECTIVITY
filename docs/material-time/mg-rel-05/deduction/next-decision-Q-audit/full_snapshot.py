"""One-pass parity against the complete previous native closed-window state."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

from audit_once import summarize
from benchmark import git_blob_id

SOURCE="33696364c384d68cfc35598301498e87afdd8a5c"
PREFIX="docs/material-time/mg-rel-05"


def git(repo,*args):
    return subprocess.check_output(["git","-C",str(repo),*args])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    repo=args.production.resolve()
    native=repo/PREFIX
    sys.path.insert(0,str(native))
    import campaign
    rows,release=campaign.validate_release(native/"PILOT-RELEASE.json",campaign.load_plan())
    revision=release["code_sha256"]
    expected_audit=json.loads(git(repo,"show",SOURCE+":"+PREFIX+"/campaign-audit.json"))
    expected_report=json.loads(git(repo,"show",SOURCE+":"+PREFIX+"/campaign-status.json"))
    raw=git(repo,"ls-tree","-r","-z",SOURCE,"--",PREFIX+"/state")
    catalog={}
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta,path=entry.split(b"\t",1)
        catalog[Path(path.decode()).name]=meta.split()[2].decode()
    count=0
    artifact_count=0
    artifact_bytes=0

    def snapshot_state(row,pinned_revision):
        nonlocal count,artifact_count,artifact_bytes
        path=campaign.state_path(row)
        pinned=catalog.get(path.name)
        if pinned is None:
            return dict(status="PENDING")
        if git_blob_id(path)!=pinned:
            raise ValueError(f"prior native state changed: {row['id']}")
        value=campaign.state(row,pinned_revision)
        if git_blob_id(path)!=pinned:
            raise ValueError(f"prior native state changed during read: {row['id']}")
        count+=1
        if value["status"]=="COMPUTED":
            artifact_count+=len(value["output_manifest"])
            artifact_bytes+=sum(a["size"] for a in value["output_manifest"])
        return value

    began=time.monotonic()
    audit,report=summarize(rows,revision,snapshot_state,campaign.check_output,campaign.sha(campaign.PLAN))
    seconds=time.monotonic()-began
    assert audit==expected_audit and report==expected_report
    result=dict(source_commit=SOURCE,revision=revision,catalog_sha256=hashlib.sha256(raw).hexdigest(),
                verified_native_states=count,artifact_entries=artifact_count,artifact_bytes=artifact_bytes,
                audit=audit,report=report,exact_report_parity=True,seconds=seconds,
                process_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,indent=2),flush=True)

if __name__=="__main__":
    main()
