"""Materialize only reviewed, family50 closed-commit source artifacts."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from coverage_mapping import projection
from native import sha
import campaign

BASE="docs/material-time/mg-rel-05"


def extract(repo,revision,destination,probes):
    repo=Path(repo).resolve()
    destination=Path(destination).resolve()
    if destination.exists() or destination.is_relative_to(repo):
        raise ValueError("archive destination must be new and outside native repo")
    revision=subprocess.check_output(["git","-C",str(repo),"rev-parse",revision+"^{commit}"],text=True).strip()
    known={p["native_probe_id"]:p for p in projection()[0]}
    if not probes or len(set(probes))!=len(probes) or not set(probes)<=known.keys():
        raise ValueError("archive requires distinct released family50 E5/E6/E7 IDs")
    def get(path):
        return subprocess.check_output(["git","-C",str(repo),"show",revision+":"+BASE+"/"+path])
    def state_path(identifier):
        return "state/"+hashlib.sha256(identifier.encode()).hexdigest()+".json"
    def absent(path):
        return subprocess.run(["git","-C",str(repo),"cat-file","-e",revision+":"+BASE+"/"+path],
                              capture_output=True).returncode!=0 and not (repo/BASE/path).exists()
    release=json.loads(get("PILOT-RELEASE.json"))
    files={"PILOT-RELEASE.json",*campaign.RUNTIME_FILES,
           *[v["path"] for v in release["ledger_files"]+release["inputs"]]}
    original_states=[]
    seen=set()
    def growth(identifier):
        if identifier in seen:return
        seen.add(identifier)
        path=state_path(identifier)
        state=json.loads(get(path))
        if state["status"]!="COMPUTED" or state["id"]!=identifier:
            raise ValueError("source state not computed")
        for parent in state["task"]["dependencies"]:
            growth(parent)
        files.add(path)
        files.update(entry["path"] for entry in state["output_manifest"])
    for probe in probes:
        path=state_path(probe)
        if not absent(path):
            raise ValueError("native original probe state present")
        original_states.append(dict(id=probe,path=path))
        growth(known[probe]["native_growth_id"])
    destination.mkdir(parents=True)
    rows=[]
    for path in sorted(files):
        if Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError("unsafe source path")
        blob=get(path)
        target=destination/path
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(blob)
        h=sha(target)
        if sha(repo/BASE/path)!=h:
            raise ValueError("live source changed from closed audit commit")
        rows.append(dict(path=path,sha256=h,size=len(blob)))
    if any(not absent(row["path"]) for row in original_states):
        raise ValueError("native original state appeared")
    return dict(commit=revision,source_path=str(destination),native_root=str(repo/BASE),
                original_states=original_states,files=rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",required=True)
    parser.add_argument("--commit",required=True)
    parser.add_argument("--destination",required=True)
    parser.add_argument("--probe-id",action="append",required=True)
    args=parser.parse_args()
    print(json.dumps(extract(args.repo,args.commit,args.destination,args.probe_id),indent=2))


if __name__=="__main__":
    main()
