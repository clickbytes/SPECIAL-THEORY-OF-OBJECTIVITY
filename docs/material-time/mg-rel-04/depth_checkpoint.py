"""Pin a stable focused-depth checkpoint, preserving the cheap evidence manifest."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
CHEAP_REV = "0e597aaafa02b561f5b089a44cd11fc94134200a"


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(name):
    return json.loads((HERE/name).read_text())


def task_key(task):
    return json.dumps(task, separators=(",", ":"))


def main():
    cheap = read("SESSION.json")
    assert cheap["rows"] == {"COMPUTED": 2040}
    assert sha(HERE/"artifact-manifest.json") == cheap["artifact_manifest_sha256"]
    for name in ("SOURCE-MANIFEST.sha256", "OPERATIONS.sha256", "DEPTH-PREFIX-DRAFT.sha256"):
        subprocess.run(["sha256sum", "-c", name], cwd=HERE, check=True)
    results = read("depth-results.json")
    plan = read("depth-focus-plan.json")
    audit = read("depth-focus-audit.json")
    selected = {task_key(task) for task in plan["selected"]}
    assert len(selected) == audit["focused_tasks"] == 324
    full_states = {task_key(row["task"]):row["status"] for row in results["tasks"]}
    assert len(full_states) == audit["full_tasks"] == 1984
    assert selected <= full_states.keys()
    focused_counts = Counter(full_states[t] for t in selected)
    assert sum(focused_counts.values()) == 324
    assert audit["counts"].get("recorded_graph_checks",0) == focused_counts.get("COMPUTED",0)+focused_counts.get("UNVERIFIED_MODES",0)
    assert audit["counts"].get("pending",0) == focused_counts.get("PENDING",0)
    baseline = read("artifact-manifest.json")
    changed = {}
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or ".pytest_cache" in path.parts or path.suffix in (".tmp", ".pyc"):
            continue
        name = str(path.relative_to(HERE))
        if name in ("artifact-manifest.json", "SESSION.json", "depth-manifest.json", "depth-session.json"):
            continue
        value = sha(path)
        if name in baseline:
            if value != baseline[name]:
                assert name == "depth-results.json", f"Cheap-stage artifact changed: {name}"
                changed[name] = value
        else:
            changed[name] = value
    manifest = HERE/"depth-manifest.json"
    manifest.write_text(json.dumps(changed, indent=2)+"\n")
    gate = next(x for x in results["screens"] if x["pair"] == [50,25])
    report = dict(campaign="MG-REL-04", scope="joint-focus", pair=[50,25], cheap_stage_revision=CHEAP_REV,
                  cheap_manifest_sha256=cheap["artifact_manifest_sha256"], focused_counts=dict(focused_counts),
                  full_counts=dict(Counter(full_states.values())), audit_counts=audit["counts"],
                  focused_gate=gate, artifact_count=len(changed), artifact_manifest_sha256=sha(manifest))
    (HERE/"depth-session.json").write_text(json.dumps(report,indent=2)+"\n")
    print(dict(focused_counts),report["full_counts"],"artifact entries",len(changed))


if __name__ == "__main__":
    main()
