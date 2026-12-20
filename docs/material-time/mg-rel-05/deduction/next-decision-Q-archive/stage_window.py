"""Stage exact immutable production evidence from completed, audited windows.

Run only by the coordinator. This does not start or pause either supervisor,
commit, modify task outputs, or change the frozen release.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def git(repo, *args, env=None, input=None):
    return subprocess.check_output(["git", "-C", str(repo), *args], input=input, env=env)


def staged_entries(repo, selected, env=None):
    result = {}
    for entry in git(repo, "ls-files", "--stage", "-z", env=env).split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        path = os.fsdecode(raw_path)
        if path not in selected:
            continue
        mode, object_id, stage = metadata.split()
        if stage != b"0":
            raise ValueError(f"unmerged selected path: {path}")
        result[path] = (mode, object_id)
    if set(result) != set(selected):
        raise ValueError("missing selected index paths")
    return result


def blob_hashes(repo, objects):
    """Read each unique staged object once through a streaming batch process."""
    proc = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    assert proc.stdin is not None and proc.stdout is not None
    values = {}
    try:
        for object_id in sorted(objects):
            proc.stdin.write(object_id + b"\n")
            proc.stdin.flush()
            header = proc.stdout.readline().split()
            if len(header) != 3 or header[:2] != [object_id, b"blob"]:
                raise ValueError(f"unexpected staged blob header: {header}")
            size = int(header[2])
            hasher = hashlib.sha256()
            remaining = size
            while remaining:
                chunk = proc.stdout.read(min(remaining, 1024 * 1024))
                if not chunk:
                    raise EOFError("short staged blob")
                hasher.update(chunk)
                remaining -= len(chunk)
            if proc.stdout.read(1) != b"\n":
                raise ValueError("missing batch delimiter")
            values[object_id] = (size, hasher.hexdigest())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("git cat-file failed")
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        proc.stdout.close()
    return values


def stage_exact(repo, expected, index_file):
    """Validate a disposable index first, then transfer exactly those entries."""
    if git(repo, "diff", "--cached", "--name-only", "-z"):
        raise ValueError("real index already contains staged changes")
    payload = b"".join(os.fsencode(name) + b"\0" for name in sorted(expected))
    with tempfile.TemporaryDirectory(prefix="mg-window-index-") as temp:
        scratch = Path(temp) / "index"
        shutil.copyfile(index_file, scratch)
        env = dict(os.environ, GIT_INDEX_FILE=str(scratch))
        began = time.monotonic()
        git(repo, "update-index", "--add", "-z", "--stdin", env=env, input=payload)
        seconds = time.monotonic() - began
        entries = staged_entries(repo, expected, env)
        actual = blob_hashes(repo, {item[1] for item in entries.values()})
        for name, (_, object_id) in entries.items():
            if actual[object_id] != expected[name]:
                raise ValueError(f"staged bytes differ from selected evidence: {name}")
        # A concurrent index writer is outside this coordinator's contract.
        if git(repo, "diff", "--cached", "--name-only", "-z"):
            raise ValueError("real index changed during verification")
        updates = b"".join(mode + b" " + object_id + b"\t" + os.fsencode(name) + b"\0"
                           for name, (mode, object_id) in sorted(entries.items()))
        git(repo, "update-index", "-z", "--index-info", input=updates)
        if staged_entries(repo, expected) != entries:
            raise ValueError("real index differs from verified scratch index")
        changed = set(os.fsdecode(name) for name in git(repo, "diff", "--cached", "--name-only", "-z").split(b"\0") if name)
        if not changed <= expected.keys():
            raise ValueError("unexpected path staged")
        return {"selected": len(expected), "changed": len(changed),
                "unique_blobs_checked": len(actual), "scratch_update_seconds": seconds}


def select_evidence(repo, mg, hist, windows):
    """Collect exact paths from the two latest archived summaries."""
    tracked = {os.fsdecode(name) for name in git(repo, "ls-files", "-z").split(b"\0")}
    relative = lambda path: str(path.relative_to(repo))
    latest = {lane: max(windows.glob(lane + "-*.json")) for lane in ("pilot", "history")}
    records = {lane: read(path) for lane, path in latest.items()}
    for lane, folder in (("pilot", mg), ("history", hist)):
        for name, sha in records[lane]["hashes"].items():
            if digest(folder / name) != sha:
                raise ValueError(f"report changed since drained audit: {lane}/{name}")
    expected = {}

    def add(path, sha=None, size=None):
        path = path.resolve()
        name = relative(path)
        value = (path.stat().st_size, digest(path))
        if sha is not None and value[1] != sha:
            raise ValueError(f"hash mismatch {name}")
        if size is not None and value[0] != size:
            raise ValueError(f"size mismatch {name}")
        if name in expected and value != expected[name]:
            raise ValueError(f"inconsistent shared artifact {name}")
        expected[name] = value

    pilot_count = 0
    cutoff = int(latest["pilot"].stem.split("-")[-1])
    for state in (mg / "state").glob("*.json"):
        if state.stat().st_mtime_ns > cutoff:
            continue
        value = read(state)
        if value.get("status") != "COMPUTED":
            continue
        pilot_count += 1
        if relative(state) in tracked:
            continue
        add(state)
        for artifact in value["output_manifest"]:
            artifact_path = mg / artifact["path"]
            key = relative(artifact_path.resolve())
            if key in expected:
                if expected[key] != (artifact["size"], artifact["sha256"]):
                    raise ValueError(f"inconsistent shared manifest {key}")
                continue
            add(artifact_path, artifact["sha256"], artifact["size"])
    if pilot_count != records["pilot"]["summaries"]["campaign-audit.json"]["checked"]:
        raise ValueError("pilot state count differs from drained audit")

    # The native historical resolver is intentionally used only for paths.
    os.chdir(hist)
    sys.path.insert(0, str(hist))
    import depth
    historical_count = 0
    for row in read(hist / "depth-historical-audit.json")["records"]:
        if row["status"] != "CHECKED":
            continue
        historical_count += 1
        task = row["task"]
        if task[0] is not None:
            task[0] = tuple(task[0])
        path = depth.result_path(task).resolve()
        if relative(path) in tracked:
            continue
        add(path)
        if task[5] == "random":
            add(path.with_suffix(".npz"), read(path)["snapshot_sha256"])
    if historical_count != records["history"]["counts"]["recorded_graph_checks"]:
        raise ValueError("historical state count differs from drained audit")
    for lane, folder in (("pilot", mg), ("history", hist)):
        for name, sha in records[lane]["hashes"].items():
            add(folder / name, sha)
    add(hist / "depth-results.json")

    # Validate the append-only compact archive itself under its index lock.
    for line in (windows / "SHA256SUMS").read_text().splitlines():
        sha, name = line.split(maxsplit=1)
        path = windows / name
        if digest(path) != sha:
            raise ValueError(f"compact evidence hash mismatch: {name}")
        if relative(path) not in tracked:
            add(path, sha)
    add(windows / "SHA256SUMS")
    add(repo / "FINDINGS.md")
    add(repo / "docs/material-time.md")
    return expected, {"pilot_completed": pilot_count,
                      "historical_completed": historical_count + 324,
                      "windows": {k: v.name for k, v in latest.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve()
    receipt = args.receipt.resolve()
    git_dir = Path(git(repo, "rev-parse", "--absolute-git-dir").decode().strip())
    mg = repo / "docs/material-time/mg-rel-05"
    hist = mg.parent / "mg-rel-04"
    windows = mg / "window-evidence"
    with (git_dir / "mg-rel-windows/index.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if git(repo, "diff", "--cached", "--name-only", "-z"):
            raise ValueError("real index already contains staged changes")
        expected, report = select_evidence(repo, mg, hist, windows)
        print(f"Selected {len(expected)} paths: {report}", flush=True)
        report.update(stage_exact(repo, expected, git_dir / "index"))
        report["selected_bytes"] = sum(size for size, _ in expected.values())
        report["evidence_digest"] = hashlib.sha256(
            json.dumps(sorted(expected.items()),separators=(",",":")).encode()
        ).hexdigest()
        receipt.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        print(json.dumps(report,indent=2,sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
