"""Pin the A4 continuation independently of its first-session manifest."""
from collections import Counter
import json
import subprocess

from checkpoint import HERE, STO, read, sha

FIRST = "a2393ed1f50167724ecc8c143da185919e3247d5"


def first_bytes(path):
    return subprocess.check_output([
        "git", "-C", str(STO), "show", FIRST + ":" + str(path.relative_to(STO))
    ])


def main():
    previous = read("SESSION.json")
    assert (HERE / "SESSION.json").read_bytes() == first_bytes(HERE / "SESSION.json")
    assert sha(HERE / "artifact-manifest.json") == previous["artifact_manifest_sha256"]
    for name, info in previous["protocols"].items():
        assert sha(HERE / name) == info["sha256"]
    depth = read("depth-extension-results.json")
    audit = read("a4-review-results.json")
    states = Counter(row["state"] for row in depth["tasks"])
    original = json.loads(first_bytes(HERE / "depth-extension-results.json"))
    assert len(depth["tasks"]) == len(original["tasks"]) == 144
    assert states == depth["task_counts"]
    assert [row["task"] for row in depth["tasks"]] == [row["task"] for row in original["tasks"]]
    for old, new in zip(original["tasks"], depth["tasks"]):
        if old["state"] == "COMPUTED":
            assert new["state"] == "COMPUTED"
    assert audit["counts"].get("recorded_graph_checks", 0) == states.get("COMPUTED", 0) + states.get("UNVERIFIED_MODES", 0)
    baseline = read("artifact-manifest.json")
    changed = {}
    for path in sorted(HERE.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix in (".tmp", ".so", ".pyc"):
            continue
        name = str(path.relative_to(HERE))
        if name in ("continuation-manifest.json", "continuation-session.json", "artifact-manifest.json", "SESSION.json"):
            continue
        value = sha(path)
        if name not in baseline or value != baseline[name]:
            changed[name] = value
    # Existing immutable completed scientific artifacts must keep their hashes.
    for name in changed.keys() & baseline.keys():
        if name.startswith(("extension-data/", "data/", "memory-data/")):
            raise AssertionError(f"Earlier scientific artifact changed: {name}")
    manifest = HERE / "continuation-manifest.json"
    manifest.write_text(json.dumps(changed, indent=2) + "\n")
    pending = [row for row in depth["tasks"] if row["state"] != "COMPUTED"]
    result = {
        "campaign": "MG-REL-03",
        "first_session_revision": FIRST,
        "original_artifact_manifest_sha256": previous["artifact_manifest_sha256"],
        "protocols": previous["protocols"],
        "coverage": dict(states),
        "new_computed": states.get("COMPUTED", 0) - 84,
        "gate_counts": depth["gate_counts"],
        "pending_or_unverified": pending,
        "audit_counts": audit["counts"],
        "changed_or_added_artifacts": len(changed),
        "continuation_manifest_sha256": sha(manifest),
    }
    (HERE / "continuation-session.json").write_text(json.dumps(result, indent=2) + "\n")
    print(result["coverage"], result["gate_counts"], "manifest entries", len(changed))


if __name__ == "__main__":
    main()
