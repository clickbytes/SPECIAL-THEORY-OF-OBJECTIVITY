"""One-method-per-process synthetic BFS time/RSS benchmark.

Run once with --method reference, deque, and cached. It never opens
campaign paths. Default star graph n=1024 is a small queue-width control, not a
release-scale benchmark.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import time
import tracemalloc

import numpy as np

import scaling
import scaling_exact_optimizations as opt


def result_hash(result):
    h = hashlib.sha256()
    for key in ("sources", "volumes", "return", "msd", "return_se", "msd_se",
                "stationary_sources", "stationary_return", "stationary_msd",
                "stationary_return_se", "stationary_msd_se"):
        value = np.ascontiguousarray(result[key])
        h.update(key.encode() + b"\0" + value.dtype.str.encode() + b"\0")
        h.update(value.tobytes())
    h.update(repr(result["distance_scale"]).encode())
    h.update(json.dumps(result["rng_state"], sort_keys=True, separators=(",", ":")).encode())
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--method", choices=("reference", "deque", "cached"), required=True)
    parser.add_argument("--n", type=int, default=1024)
    args = parser.parse_args()
    if args.n < 2:
        raise ValueError("n must be at least two")
    edges = np.asarray([(0, i) for i in range(1, args.n)], dtype=np.int64)
    graph_sha256 = hashlib.sha256(np.ascontiguousarray(edges).tobytes(order="C")).hexdigest()
    adj = scaling._adjacency(args.n, edges)
    rng = np.random.default_rng(np.random.SeedSequence([0xE705A11, args.n, 77]))
    run = {"reference": opt.reference_walk_bundle,
           "deque": opt.deque_walk_bundle,
           "cached": opt.cached_walk_bundle}[args.method]
    tracemalloc.start()
    started = time.perf_counter()
    result = run(args.n, adj, rng)
    wall = time.perf_counter() - started
    _, python_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(json.dumps({
        "scope": "synthetic-only", "method": args.method, "graph": "star",
        "n": args.n, "m": len(edges), "graph_edges_sha256": graph_sha256,
        "source_count": len(result["sources"]),
        "stationary_draw_count": len(result["stationary_sources"]),
        "wall_seconds": wall, "tracemalloc_peak_bytes": python_peak,
        "process_peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "canonical_outputs_sha256": result_hash(result),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
