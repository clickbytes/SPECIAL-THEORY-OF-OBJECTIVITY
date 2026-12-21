"""Read-only stable native-route registry across the R3 and R4 manifest contracts."""
from collections import Counter
import json
from pathlib import Path

from coverage_mapping import HERE  # establishes the native helper import path
from native import digest, sha

CONTRACTS = {
    "mgrel05.full-probe.R3-executor-v1": "MG5-PROBE-R3-",
    "mgrel05.full-probe.R4-fast-first-v1": "MG5-PROBE-R4-",
}


def routing(manifests):
    seen = {}; details = []
    for value in manifests:
        root = Path(value).resolve()
        header = json.loads((root/"manifest.json").read_bytes())
        h = sha(root/"manifest.json")
        prefix = CONTRACTS.get(header.get("schema"))
        if (prefix is None or (root/"manifest.sha256").read_text().strip() != h
                or header["tasks_sha256"] != sha(root/"tasks.jsonl")
                or header["coverage_sha256"] != sha(root/"coverage.jsonl")
                or digest(header["code"]) != header["code_sha256"]):
            raise ValueError(f"manifest integrity or unsupported engine schema: {root}")
        tasks = [json.loads(line) for line in (root/"tasks.jsonl").read_text().splitlines()]
        coverage = [json.loads(line) for line in (root/"coverage.jsonl").read_text().splitlines()]
        ready = [c for c in coverage if c["status"] == "READY"]
        if (len(tasks) != header["ready"] or len(coverage) != header["requested"]
                or dict(Counter(c["status"] for c in coverage)) != header["coverage_counts"]
                or len(ready) != len(tasks) or len({c["final_id"] for c in ready}) != len(ready)
                or {c["final_id"]:c["native_probe_id"] for c in ready} != {
                    t["id"]:t["identity"]["native_probe_id"] for t in tasks}):
            raise ValueError("manifest coverage denominator or task mapping mismatch")
        for task in tasks:
            identity = task["identity"]
            probe = identity["native_probe_id"]
            if (task["id"] != prefix + digest(identity)
                    or identity["release_code_sha256"] != header["code_sha256"]
                    or identity["native_release_sha256"] != header["native_release_sha256"]):
                raise ValueError("engine identity binding mismatch")
            if probe in seen:
                raise ValueError(f"global native probe routing collision: {probe}")
            seen[probe] = dict(manifest_sha256=h,task_id=task["id"])
        details.append(dict(root=str(root),manifest_sha256=h,assigned=len(tasks)))
    return dict(manifests=details,assigned=len(seen),routes=seen)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", action="append", default=[])
    args = parser.parse_args()
    print(json.dumps(routing(args.manifest),indent=2))
