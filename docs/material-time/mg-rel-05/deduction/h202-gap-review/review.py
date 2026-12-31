"""Offline family-50 diagnostics. No production queue or state access."""
from contextlib import ExitStack
from copy import deepcopy
from pathlib import Path
import gzip
import hashlib
import json
import os
import sys

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
ENGINE = HERE.parent / "next-dynamics-full-g7"
CENSUS = ENGINE / "routing-evidence/closed-100-engine-census.json.gz"
CENSUS_SHA = "792b7b635d5f34ea9fd1fcccc70a094883824336a81bd746d2170a2369254b49"
OLD_ENGINE = "b96673998a99c1f02dc93dfbe8c9a2229595c236dfdbd48fb23563cb3a924241"
CASES = {f"{g}{root}-{tag}": (g, root, tag) for g in ("B","TD")
         for root in (0,1) for tag in ("base","10")}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def census():
    check(sha(CENSUS) == CENSUS_SHA, "census digest changed")
    with gzip.open(CENSUS) as infile:
        return json.load(infile)


def verify_growth(label, meta, snapshot, metadata):
    """Check the released native growth receipt for additional pilot inputs."""
    task_id = "grow:"+label
    key = hashlib.sha256(task_id.encode()).hexdigest()
    receipt = json.loads((LAB/"state"/(key+".json")).read_bytes())
    release = LAB/"PILOT-RELEASE.json"
    check(sha(release)=="c89a1a3d837d939e0d92014b94b54a8238c4d356b25fc4e854bf96aae491ee70",
          "pilot release")
    manifest = json.loads(release.read_bytes())
    check(receipt["id"]==task_id and receipt["status"]=="COMPUTED"
          and receipt["code_sha256"]==manifest["code_sha256"]
          and receipt["output"]["task"]==meta["task"],"growth unavailable")
    for item in manifest["ledger_files"]:
        ledger = LAB/item["path"]
        check(sha(ledger)==item["sha256"], "release ledger")
        if any(json.loads(line)==receipt["task"] for line in ledger.read_bytes().splitlines()
               if task_id.encode() in line):
            break
    else:
        raise ValueError("unreleased growth task")
    for path in (snapshot,metadata):
        wanted = dict(path=str(path.relative_to(LAB)),size=path.stat().st_size,sha256=sha(path))
        check(wanted in receipt["output_manifest"],"output receipt mismatch")


def graph(case, generation=7, history=202):
    check(history in range(201,209), 'pilot only')
    check(generation in (6,7), 'generation')
    dims = {6:(37326,46656), 7:(223950,279936)}[generation]
    grammar, root, tag = CASES[case]
    label = f"f50-h{history}-r{root}-q05000-a02500-b02500-{grammar}-candidate"
    directory = LAB / "data" / label
    file = directory / f"g{generation}-{tag}.npz"
    meta = directory / f"g{generation}-{tag}.meta-v1.json"
    row = json.loads(meta.read_bytes())
    check(row["task_id"] == label and row["task"] == dict(family=50, history=history,
          root=root, q=50, a=25, b=25, kernel="candidate", match_kernel=None,
          grammar=grammar), "wrong task")
    check((row["generation"], row["schedule"], row["initial_graph"]) ==
          (generation, "uniform_edge", "single_edge"), "wrong domain")
    if history not in (202,203):
        verify_growth(label, row, file, meta)
    file_sha = sha(file)
    check(file_sha == row["native_snapshot_sha256"], "snapshot changed")
    if tag == "10":
        check(row["source_snapshot_sha256"] == sha(directory / f"g{generation}-base.npz"), "pair mismatch")
    with np.load(file, allow_pickle=False) as arrays:
        n, edges = int(arrays["n"]), arrays["edges"]
    check(n == row["n"] == dims[0] and edges.shape == (row["M"],2) == (dims[1],2)
          and edges.dtype == np.int32 and edges.min() >= 0 and edges.max() < n
          and np.all(edges[:,0] != edges[:,1]), "graph size or endpoint")
    ordered = np.sort(edges.astype("<i8"), axis=1)
    ordered = ordered[np.lexsort((ordered[:,1], ordered[:,0]))]
    check(hashlib.sha256(ordered.tobytes()).hexdigest() == row["graph_sha256"], "graph hash")
    check(np.all(np.any(ordered[1:] != ordered[:-1], axis=1)), "duplicate edge")
    a = csr_matrix((np.ones(len(edges), dtype=np.int32), edges.T), shape=(n,n))
    a = (a+a.T).tocsr()
    check(connected_components(a, directed=False, return_labels=False) == 1, "disconnected")
    probe = f"probe:{label}:g{generation}:{tag}"
    entries = [r for r in census()["rows"] if r["native_probe_id"] == probe]
    check(len(entries)==1,"census key")
    expected = "DEFERRED_G7_REVIEW" if generation==7 and history!=201 else "PRIOR_OR_RESERVED"
    if history>=205 and entries[0]["growth_status"]!="COMPUTED":
        expected = "BLOCKED_GROWTH"
    check(entries[0]["status"]==expected,"historical routing conflict")
    return n, edges, a, dict(probe=probe, snapshot=file_sha, metadata=sha(meta),
                             graph=row["graph_sha256"], metadata_status=row["metadata_status"])


def engine():
    sys.path.insert(0,str(ENGINE))
    import fast_executor as fast
    manifest = fast.code_manifest()
    old = census()["engine"]["code"]
    normalized = {**manifest, **{k:old[k] for k in ("python","scipy","numpy")}}
    check(fast.digest(normalized) == OLD_ENGINE, "solver sources changed")
    return fast


def inventory():
    f = engine()
    manifest = f.code_manifest()
    return dict(census=CENSUS_SHA, seed=census()["seed"], code=f.digest(manifest),
                versions={k:manifest[k] for k in ("python","scipy","numpy")},
                inputs={case:graph(case)[3] for case in CASES})


def compare(f, n, edges):
    test = f.fast_first(n, edges)
    reference = f.call_candidate(f.N02, n, edges)
    route = test["fast_first"]["selected"]
    valid = (route=="fast" and f.selected_gate(test,n)
             and f.n02_gate(reference) and f.fast_gate(test["fast_first"]["candidate"]))
    if not valid:
        return dict(status="HOLD", route=route, test=f.clean(test), reference=f.clean(reference))
    corrupted = deepcopy(test["fast_first"]["candidate"])
    corrupted["brackets"][-1]["lower_counts"][0]["count"] = 2
    rejected = not f.fast_gate(corrupted)
    def interval(r):
        b = r["brackets"][-1]
        return [b["lower"], b["upper"]]
    x, y = interval(test), interval(reference)
    overlap = max(x[0], y[0]) <= min(x[1], y[1])
    rel = abs(test["gap"]/reference["gap"]-1)
    passed = overlap and rel <= 1e-7 and rejected
    return dict(status="PASS" if passed else "FAIL", route=route, fast=test["gap"],
                n02=reference["gap"], relative_difference=rel, fast_interval=x,
                n02_interval=y, overlap=overlap, rejects_corruption=rejected,
                max_residual=max(test["estimate"]["max_residual"],reference["estimate"]["max_residual"]),
                max_null_residual=max(test["estimate"]["null_residual"],reference["estimate"]["null_residual"]))


def propagation(f, case, n, edges):
    b = case.split("-")[0]+"-base"
    nb, eb, _, identity = graph(b)
    r3 = f.engine
    seed = r3.atomic.source_seed(census()["seed"], identity["probe"])
    with ExitStack() as stack:
        r3.install(stack)
        ids = r3.atomic.source_ids(nb, eb, seed)
        _, output = r3.stream_propagate(n, edges, seed, source_override=ids)
    src = output["sources"]
    check({k:s["source_vertex"] for k,s in src.items()} == ids, "source changed")
    h = [row["mass_check"]["relative_mass_error"] for s in src.values() for row in s["heat"]]
    w = [row["centered_relative_energy_error"] for s in src.values()
         for v in s["wave"] for row in v["rows"]]
    check(np.isfinite(h+w).all(), "nonfinite propagation")
    return dict(sources=ids, heat_error=max(h), wave_error=max(w), heat_count=len(h),
                wave_count=len(w), status="PASS" if max(h)<=1e-10 and max(w)<=.02 else "FLAG")


def solve(case):
    f = engine()
    n, edges, _, _ = graph(case)
    record = {}
    for key, op in (("gap",lambda:compare(f,n,edges)),
                    ("conservation",lambda:propagation(f,case,n,edges))):
        try:
            record[key] = op()
        except Exception as exc:
            record[key] = dict(status="HOLD",reason=repr(exc))
    return record


def emit(data):
    print(json.dumps(data, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    if sys.argv[1] == "inventory":
        emit(inventory())
    elif sys.argv[1] == "solve":
        emit(solve(sys.argv[2]))
