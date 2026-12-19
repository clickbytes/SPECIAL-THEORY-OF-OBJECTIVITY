"""Verify frozen protocols and build the session artifact manifest."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
STO=HERE.parents[2]


def sha(path):
    digest=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()


def read(name):
    return json.loads((HERE/name).read_text())


def main():
    frozen={"PROTOCOL.md":"64c1c15","ADDENDUM-01.md":"6cf779b",
            "ADDENDUM-02.md":"7d90671","ADDENDUM-03.md":"472d22d"}
    protocol_hashes={}
    for name,commit in frozen.items():
        path=HERE/name
        expected=hashlib.sha256(subprocess.check_output(
            ["git","-C",str(STO),"show",commit+":"+str(path.relative_to(STO))])).hexdigest()
        assert sha(path)==expected
        hash_name="protocol.sha256" if name=="PROTOCOL.md" else name.lower().replace(".md",".sha256")
        assert (HERE/hash_name).read_text().split()[0]==expected
        protocol_hashes[name]=dict(sha256=expected,commit=commit)
    initial=read("results.json")
    expansion=read("extension-results.json")
    memory=read("memory-results.json")
    depth=read("depth-extension-results.json")
    assert initial["cheap_rows"]==initial["expected_cheap_rows"]==624
    assert initial["full_rows"]==initial["expected_primary_depth"]==40
    assert expansion["rows"]==expansion["expected_rows"]==420
    assert memory["rows"]==memory["expected_rows"]==480
    assert read("snapshot-audit.json")["checks"]["snapshot_rows"]==1044
    assert read("memory-audit.json")["checks"]["snapshot_rows"]==480
    assert read("trap-audit.json")["count"]==216
    assert not initial["failures"] and not expansion["failures"]
    assert sum(depth["task_counts"].values())==144
    files={}
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix==".tmp":continue
        if path.name in ("artifact-manifest.json","SESSION.json"):continue
        files[str(path.relative_to(HERE))]=sha(path)
    manifest=HERE/"artifact-manifest.json"
    manifest.write_text(json.dumps(files,indent=2)+"\n")
    session={
        "campaign":"MG-REL-03","status":"first_session_checkpoint","source_revision":"7b6d818766fdd23a303a0a755ba2aa8794e574ba",
        "protocols":protocol_hashes,"artifact_count":len(files),"artifact_manifest_sha256":sha(manifest),
        "coverage":{"primary_cheap":624,"primary_depth":40,
                    "larger_window":420,"memory":480,"bridge_audit":216,
                    "verified_independent_snapshots":1524,"focused_depth":depth["task_counts"]},
        "original_full_counts":{str(x["p"]):x["full_counts"] for x in initial["primary"]},
        "focused_full_gate_counts":depth["gate_counts"],
        "pending_focused_tasks":[r for r in depth["tasks"] if r["state"]!="COMPUTED"],
        "native_test_log":(HERE/"pytest.log").read_text(),
        "models":{"MG3-IID-DT":{"status":"parameter sensitivity","parents":["MG06-GRAMMAR","MG2-GROWTH-C0","MG2-GEOM-PERTURB"]},
                  "MG3-LINEAGE":{"parents":["MG2-GEOM-PERTURB","MG2-GROWTH-C0"],"depth":3}},
        "python":sys.version}
    (HERE/"SESSION.json").write_text(json.dumps(session,indent=2)+"\n")
    print("Protocols verified",len(protocol_hashes),"artifacts",len(files),depth["task_counts"])


if __name__=="__main__":
    main()
