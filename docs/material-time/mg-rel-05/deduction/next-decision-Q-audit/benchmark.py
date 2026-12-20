"""Matched archived native audit/report benchmark, no production writes."""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

from audit_once import summarize

SOURCE="7fc7ef76ddb26dc51935b93775d66991080038a4"


def git_blob_id(path):
    raw=path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()


def select(repo, native, rows, campaign):
    prefix="docs/material-time/mg-rel-05/state"
    output=subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","-z",SOURCE,"--",prefix])
    pinned={}
    for entry in output.split(b"\0"):
        if not entry:
            continue
        meta,path=entry.split(b"\t",1)
        pinned[Path(path.decode()).name]=meta.split()[2].decode()
    found=[row for row in rows if campaign.state_path(row).name in pinned]
    selected=[]
    for kind in ("growth","depth"):
        choices=sorted((r for r in found if r["kind"]==kind),key=lambda r:campaign.state_path(r).name)
        if len(choices)<128:
            raise ValueError(f"insufficient archived {kind} controls")
        selected.extend(choices[:128])
    return selected,pinned


def assert_states(rows,pinned,campaign):
    for row in rows:
        path=campaign.state_path(row)
        if git_blob_id(path)!=pinned[path.name]:
            raise ValueError(f"live state diverged from committed benchmark fixture {row['id']}")


def legacy(rows,campaign):
    errors=[]
    checked=0
    for row in rows:
        current=campaign.state(row)
        if current["status"]=="COMPUTED":
            try:
                assert campaign.check_output(row)
                checked+=1
            except Exception as exc:
                errors.append(dict(id=row["id"],error=repr(exc)))
        elif current["status"] in ("STALE","CORRUPT"):
            errors.append(dict(id=row["id"],status=current["status"],reason=current.get("reason")))
    return dict(checked=checked,errors=errors),campaign.report(rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    repo=args.production.resolve()
    native=repo/"docs/material-time/mg-rel-05"
    sys.path.insert(0,str(native))
    import campaign
    rows,release=campaign.validate_release(native/"PILOT-RELEASE.json",campaign.load_plan())
    revision=release["code_sha256"]
    plan_sha=campaign.sha(campaign.PLAN)
    selected,pinned=select(repo,native,rows,campaign)
    assert_states(selected,pinned,campaign)
    snapshots=[{"id":r["id"],"state_blob":pinned[campaign.state_path(r).name]} for r in selected]
    # The counts describe selected unique immutable state artifacts, not all campaign output.
    statuses=[campaign.state(row,revision) for row in selected]
    assert all(value["status"]=="COMPUTED" for value in statuses)
    artifact_count=sum(len(value["output_manifest"]) for value in statuses)
    artifact_bytes=sum(a["size"] for value in statuses for a in value["output_manifest"])
    methods={"legacy":lambda:legacy(selected,campaign),
             "one_pass":lambda:summarize(selected,revision,campaign.state,campaign.check_output,plan_sha)}
    timings=[]
    reference=None
    for order in (("legacy","one_pass"),("one_pass","legacy")):
        for method in order:
            assert_states(selected,pinned,campaign)
            began=time.monotonic()
            result=methods[method]()
            seconds=time.monotonic()-began
            assert_states(selected,pinned,campaign)
            if reference is None:
                reference=result
            assert result==reference
            assert result[0]==dict(checked=len(selected),errors=[])
            timings.append(dict(method=method,seconds=seconds))
            print(method,seconds,flush=True)
    output=dict(source_commit=SOURCE,revision=revision,selected=snapshots,artifacts=artifact_count,
                artifact_bytes=artifact_bytes,exact_parity=True,audit=reference[0],report=reference[1],
                timings=timings,native_legacy_report_visits=sum(2+len(r["experiments"]) for r in selected),
                one_pass_state_visits=len(selected))
    args.output.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    main()
