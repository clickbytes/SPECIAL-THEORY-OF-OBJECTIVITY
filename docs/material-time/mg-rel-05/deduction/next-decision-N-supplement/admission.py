"""Plan the narrow benchmark-qualified E7 candidate, without dispatch."""
import argparse
import json
from pathlib import Path
import shutil
import sys

from native import HERE,NativeCatalog,sha
import supplement as s


def candidate(native_root,workspace,output):
    current=json.loads((HERE/"benchmark-large.json").read_text())
    fixtures={(r["g"],r["root"],r["tag"]):r for r in current["fixtures"]}
    probes=[]; held=[]
    for g in (6,7):
        for root in (0,1):
            pair=[fixtures[(g,root,tag)] for tag in ("base","10")]
            if all(row["status"]=="PARITY_PASS" for row in pair):
                probes.extend(row["probe"] for row in pair)
            else:
                held.append(dict(g=g,root=root,status="HELD_PAIR",reasons=[row["status"] for row in pair]))
    if not probes:
        raise ValueError("no qualified paired pilot inputs")
    cat=NativeCatalog(native_root)
    s.plan(native_root,workspace,probes,20261221)
    root=Path(workspace).absolute()
    manifest,tasks,manifest_sha,cat=s.checked_catalog(root,native_root)
    if len(tasks)!=len(probes):
        raise ValueError("candidate count mismatch")
    ids={row["id"] for row in tasks}
    if len(ids)!=len(tasks) or ids&cat.rows.keys():
        raise ValueError("candidate/native ID collision")
    prior=json.loads((HERE/"dryrun-evidence/archive/tasks.jsonl").read_text())
    if prior["id"] in ids:
        raise ValueError("candidate/prior supplement ID collision")
    references={row["probe"]:row["input"] for row in current["fixtures"] if row["status"]=="PARITY_PASS"}
    source_pairs={}
    for task in tasks:
        identity=task["identity"]
        probe=identity["native"]["native_probe_id"]
        native=cat.probe(probe)
        base=probe.rsplit(":",1)[0]+":base"
        if (native["task"]["family"]!=50 or native["task"]["grammar"]=="C"
                or identity["native"]!=references[probe] or identity["source_reference"]!=references[base]
                or identity["seed"]!=20261221):
            raise ValueError("candidate benchmark identity mismatch")
        s.verify_input(cat,task)
        if s.inspect_state(root,task,manifest_sha)["status"]!="PENDING":
            raise ValueError("candidate must remain unexecuted")
        pair=(identity["seed_words"],identity["source_ids"])
        if base in source_pairs and source_pairs[base]!=pair:
            raise ValueError("candidate source pairing mismatch")
        source_pairs[base]=pair
    report=dict(status="CANDIDATE_ONLY_NO_DISPATCH",benchmark_sha256=sha(HERE/"benchmark-large.json"),
                native_release_sha256=cat.release_hash,manifest_sha256=manifest_sha,
                candidate_count=len(tasks),unique_count=len(ids),native_ledger_count=len(cat.rows),
                native_id_collisions=0,prior_supplement_collisions=0,pairs=len(source_pairs),
                held=held,seed=20261221,all_family50=True,all_pending=True,
                source_pairs=[dict(base=key,seed_words=value[0],source_ids=value[1]) for key,value in sorted(source_pairs.items())],
                ids=sorted(ids))
    output=Path(output)
    if output.exists():
        raise ValueError("candidate evidence already exists")
    output.mkdir()
    for name in ("manifest.json","manifest.sha256","tasks.jsonl"):
        shutil.copyfile(root/name,output/name)
    (output/"admission-check.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--native-root",required=True)
    p.add_argument("--workspace",required=True)
    p.add_argument("--output",required=True)
    args=p.parse_args()
    candidate(args.native_root,args.workspace,args.output)
