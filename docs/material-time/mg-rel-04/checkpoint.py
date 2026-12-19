"""Pin the complete MG4 cheap result, controls and reproducible evidence."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(name):
    return json.loads((HERE/name).read_text())


def main():
    for name in ("SOURCE-MANIFEST.sha256", "OPERATIONS.sha256", "DEPTH-PREFIX-DRAFT.sha256"):
        subprocess.run(["sha256sum", "-c", name], cwd=HERE, check=True)
    results = read("cheap-results.json")
    breadth = read("audit-breadth.json")
    extension = read("audit-extension.json")
    assert sum(results["rows"].values()) == results["expected_rows"] == 2040
    assert breadth["tasks"] == extension["tasks"] == 204
    assert not breadth["errors"] and not extension["errors"]
    assert breadth["counts"]["COMPUTED"] == 1632
    assert extension["counts"]["COMPUTED"] == 2040
    assert extension["counts"]["AUDIT_COMPUTED"] == 816
    assert results["rows"] == {"COMPUTED": 2040}
    depth = read("depth-results.json")
    drift = read("drift-summary.json")
    assert len(drift["groups"]) == 64
    manifest = HERE/"artifact-manifest.json"
    session = HERE/"SESSION.json"
    artifacts = {}
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or ".pytest_cache" in path.parts or path.suffix in (".tmp", ".pyc"):
            continue
        if path in (manifest, session):
            continue
        artifacts[str(path.relative_to(HERE))] = sha(path)
    manifest.write_text(json.dumps(artifacts, indent=2)+"\n")
    data = dict(campaign="MG-REL-04", status="complete_cheap_stage", source_MG3_commit="9ff4d7cd6b528bb14bfa2e7f25f18c02862b35b0",
                frozen_protocol_revision="285e94940a8e7b4acc26a1a4dcd9c2765df797d7",
                source_manifest_sha256=sha(HERE/"SOURCE-MANIFEST.sha256"), artifact_manifest_sha256=sha(manifest),
                artifact_count=len(artifacts), rows=results["rows"], independent_audit=extension["counts"],
                eligible=[dict(pair=p["parameters"], branches=[b for b,v in p["branches"].items() if v["eligible"]]) for p in results["pairs"]],
                depth_tasks=len(depth["tasks"]), pending_depth=sum(x["status"]=="PENDING" for x in depth["tasks"]))
    session.write_text(json.dumps(data, indent=2)+"\n")
    print(data)


if __name__ == "__main__":
    main()
