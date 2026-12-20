"""E3 deterministic replay of immutable MG4 sequences and frozen-graph interventions."""
from pathlib import Path
import argparse
import hashlib
import json
import time

import numpy as np
import mechanisms as m

HERE = m.HERE
ARCHIVE = HERE.parent / "mg-rel-04"
OUTPUT = HERE / "historical-replay"
QUEUE = OUTPUT / "tasks.jsonl"
STATE = OUTPUT / "state"
SOURCE_REVISION = "0e597aaafa02b561f5b089a44cd11fc94134200a"
SOURCE_MANIFEST_HASH = "51779f123f9ffb015e9769ad4f303a6e2d63a99c47dd8b0205a8ed93b799b4b9"


def archive_jobs():
    directories = sorted(path.parent.name for path in (ARCHIVE/"data").glob("*/g7-base.json"))
    assert len(directories) == len(set(directories)) == 204
    return directories


def build_queue():
    """Stable manifest for every archived base-branch history."""
    jobs = []
    for name in archive_jobs():
        jobs.append(dict(id="replay:"+name, name=name, status="PENDING",
                         source_revision=SOURCE_REVISION,
                         source_manifest_sha256=SOURCE_MANIFEST_HASH))
    return jobs


def queue_hash():
    return hashlib.sha256(QUEUE.read_bytes()).hexdigest()


def state_path(job):
    return STATE/(hashlib.sha256(job["id"].encode()).hexdigest()+".json")


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(value, sort_keys=True, indent=2)+"\n")
    temp.replace(path)


def load_queue():
    jobs = [json.loads(line) for line in QUEUE.read_text().splitlines() if line.strip()]
    assert len(jobs)==204 and len({j["id"] for j in jobs})==204
    assert [j["name"] for j in jobs] == archive_jobs()
    return jobs


def task_status(job):
    path=state_path(job)
    if not path.exists(): return dict(status="PENDING")
    try: result=json.loads(path.read_text())
    except (OSError,ValueError): return dict(status="CORRUPT")
    if result.get("id") != job["id"] or result.get("queue_sha256") != queue_hash():
        return dict(status="STALE")
    return result


def verified_manifest():
    path = ARCHIVE/"artifact-manifest.json"
    assert m.mg4.run.hash_file(path) == SOURCE_MANIFEST_HASH
    return json.loads(path.read_text())


def verify_source(path, manifest):
    key = str(path.relative_to(ARCHIVE))
    actual = m.mg4.run.hash_file(path)
    assert manifest[key] == actual, key
    return actual


def result_path(name):
    return OUTPUT/f"{name}.json"


def replay_complete(name):
    path = result_path(name)
    if not path.exists():
        return False
    try: data = json.loads(path.read_text())
    except (OSError,ValueError): return False
    return (data.get("status") == "COMPUTED" and data.get("source_revision") == SOURCE_REVISION
            and data.get("source_manifest_sha256") == SOURCE_MANIFEST_HASH
            and data.get("archive") == name and len(data.get("checkpoints",[])) == 5)


def replay_archive_task(name):
    if name not in archive_jobs():
        raise ValueError("Name must be one of the 204 immutable MG4 branch histories")
    if replay_complete(name):
        return dict(name=name,status="EXISTS")
    start = time.monotonic()
    manifest = verified_manifest()
    directory = ARCHIVE/"data"/name
    path = directory/"sequence-g7.npy"
    sequence_hash = verify_source(path,manifest)
    verify_source(path.with_suffix(".json"),manifest)
    sequence = m.mg4.load_sequence(path)
    assert sequence is not None and len(sequence) == (m.TARGETS[-1]-2)//4
    first_path = directory/"g3-base.json"
    verify_source(first_path,manifest)
    first = json.loads(first_path.read_text())
    root, rep = first["root"], first["history"]
    assert first["family"] == 8
    params = first["pair"]
    q, epsilon = (v/100 for v in params) if params else (.50,.25)
    graph = m.TrackedGraph(root)
    draw = m.mg4.rng(rep,0)
    exposure = dict(positive=0.,negative=0.,boundary=0.,net=0.)
    checkpoints = []
    ages = []
    limits = {(n-2)//4:g for g,n in zip(m.GENERATIONS,m.TARGETS)}
    for t,birth in enumerate(sequence,1):
        index = int(draw.integers(len(graph.edges)))
        ages.append(graph.parent_age(index))
        M = len(graph.edges)
        factor = 6/(M+5)/(m.LATTICE*M)
        for k in ("positive","negative","boundary"):
            exposure[k] += factor*graph.counts[k]
        exposure["net"] += 6/(M+5)*graph.delta
        graph.replace(index,int(birth))
        if t not in limits:
            continue
        g = limits[t]
        source_path = directory/f"g{g}-base.json"
        source_hash = verify_source(source_path,manifest)
        source = json.loads(source_path.read_text())
        assert source["status"] == "COMPUTED"
        assert graph.n == source["n"] and graph.d_count == source["local"]["active_D_count"]
        assert int(sequence[:t].sum()) == source["D_count"]
        graph_hash = m.mg4.run.hash_edges(graph.edges)
        assert graph_hash == source["graph_sha256"]
        assert abs(graph.delta-source["local"]["delta"]) < 1e-10
        decomposition = graph.verify()
        assert abs(exposure["net"]-(exposure["positive"]-exposure["negative"]+exposure["boundary"])) < 1e-10
        if source["branch"] == "candidate":
            # The prior stochastic rule's copy drift is the weighted signed exposure.
            expected = (1-q)*(1-epsilon)*exposure["net"]
            assert abs(expected-source["local"]["cumulative_drift"]["interface"]) < 1e-10
        checkpoints.append(dict(generation=g,source_row_sha256=source_hash,graph_sha256=graph_hash,
                                active_D_share=graph.d_count/len(graph.edges),D_count=int(sequence[:t].sum()),
                                decomposition=decomposition,cumulative_structure_exposure=dict(exposure),
                                parent_age_sha256=hashlib.sha256(np.asarray(ages,dtype="<i8").tobytes()).hexdigest(),
                                source_parameter_interventions=graph.frozen_intervention(q,epsilon,epsilon),
                                focused_parameter_interventions=graph.frozen_intervention(.50,.25,.25)))
    result = dict(status="COMPUTED",archive=name,source_revision=SOURCE_REVISION,source_manifest_sha256=SOURCE_MANIFEST_HASH,
                  source_sequence_sha256=sequence_hash,source_history=rep,source_root=root,source_pair=params,
                  source_branch=first["branch"],checkpoints=checkpoints,seconds=time.monotonic()-start)
    m.mg4.run.atomic_json(result_path(name),result)
    return dict(name=name,status="COMPUTED",seconds=result["seconds"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive",help="Single immutable MG4 branch folder basename")
    parser.add_argument("--list",action="store_true",help="List archived task names; no replay")
    parser.add_argument("--status",action="store_true",help="Count completed archived replays; no replay")
    parser.add_argument("--plan",action="store_true",help="Create or validate deterministic 204-task queue")
    parser.add_argument("--queue-status",action="store_true",help="Summarize queue task states")
    parser.add_argument("--resume",action="store_true",help="Resume pending/corrupt/failed replay tasks")
    args = parser.parse_args()
    if args.list:
        print(json.dumps(archive_jobs()))
    elif args.status:
        print(json.dumps(dict(expected=204,completed=sum(replay_complete(n) for n in archive_jobs()))))
    elif args.plan:
        OUTPUT.mkdir(parents=True,exist_ok=True)
        content="".join(json.dumps(j,sort_keys=True)+"\n" for j in build_queue())
        if QUEUE.exists(): assert QUEUE.read_text()==content, "Frozen replay queue differs"
        else: QUEUE.write_text(content)
        print(json.dumps(dict(expected=204,plan_sha256=queue_hash())))
    elif args.queue_status:
        jobs=load_queue(); counts={}
        for j in jobs:
            s=task_status(j)["status"];counts[s]=counts.get(s,0)+1
        print(json.dumps(dict(expected=204,counts=counts,plan_sha256=queue_hash())))
    elif args.resume:
        jobs=load_queue(); qhash=queue_hash()
        for job in jobs:
            if task_status(job)["status"] in ("COMPUTED",): continue
            try:
                result=replay_archive_task(job["name"])
                record=dict(id=job["id"],queue_sha256=qhash,**result)
            except Exception as exc:
                record=dict(id=job["id"],queue_sha256=qhash,name=job["name"],status="FAILED",error=repr(exc))
            atomic_json(state_path(job),record)
            print(json.dumps({k:record.get(k) for k in ("id","status","error")}),flush=True)
    elif args.archive:
        print(json.dumps(replay_archive_task(args.archive)),flush=True)
    else:
        parser.error("Choose --archive, --list or --status")


if __name__ == "__main__":
    main()
