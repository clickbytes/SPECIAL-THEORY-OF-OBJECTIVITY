"""One-process-at-a-time g7-size synthetic exact BFS parity benchmark.

This analysis-only harness never opens campaign paths. Its graph is a fixed,
seeded cycle plus random shortcut edges with the same n and m as the recorded
g7 size used for planning. Run prepare, then each method in a fresh process.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import resource
import time
import tracemalloc
from pathlib import Path

import numpy as np

import scaling
import scaling_exact_optimizations as opt

N = 223_950
M = 279_936
GRAPH_SEED = 0xE705A11
METHOD_SEED = 0xE705A11
MEMORY_CAP = 3 * 1024**3


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def edge_sha(edges):
    return hashlib.sha256(np.ascontiguousarray(edges, dtype=np.int64).tobytes()).hexdigest()


def prepare(path):
    rng = np.random.default_rng(np.random.SeedSequence([GRAPH_SEED, N, M]))
    rows = [(i, i + 1) for i in range(N - 1)] + [(N - 1, 0)]
    seen = {(min(u, v), max(u, v)) for u, v in rows}
    while len(rows) < M:
        u, v = map(int, rng.integers(0, N, size=2))
        if u == v:
            continue
        edge = (min(u, v), max(u, v))
        if edge in seen:
            continue
        seen.add(edge)
        rows.append(edge)
    edges = np.asarray(rows, dtype=np.int64)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, n=np.asarray([N]), edges=edges)
    return {"scope": "synthetic-only", "n": N, "m": M,
            "graph_seed_words": [GRAPH_SEED, N, M], "ordered_edges_sha256": edge_sha(edges),
            "graph_file_sha256": sha256_file(path), "path": str(Path(path).resolve())}


def _result_hash(result):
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


def run(graph_path, method, output_path):
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_CAP, MEMORY_CAP))
    with np.load(graph_path, allow_pickle=False) as z:
        n = int(z["n"][0])
        edges = np.asarray(z["edges"], dtype=np.int64)
    if n != N or len(edges) != M:
        raise ValueError("synthetic graph dimensions differ from fixed g7-size benchmark")
    adj = scaling._adjacency(n, edges)
    rng = np.random.default_rng(np.random.SeedSequence([METHOD_SEED, n, 77]))
    fn = {"reference": opt.reference_walk_bundle,
          "cached": opt.cached_walk_bundle}[method]
    tracemalloc.start()
    started = time.perf_counter()
    result = fn(n, adj, rng)
    wall = time.perf_counter() - started
    _, python_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    payload = {"scope": "synthetic-only", "method": method, "n": n, "m": len(edges),
        "graph_file_sha256": sha256_file(graph_path), "ordered_edges_sha256": edge_sha(edges),
        "rng_seed_words": [METHOD_SEED, n, 77], "source_count": len(result["sources"]),
        "stationary_draw_count": len(result["stationary_sources"]),
        "unique_cached_sources_upper_bound": 2 * len(result["sources"]),
        "distance_cache_theoretical_bytes_upper_bound": int(2 * len(result["sources"]) * n * 4),
        "wall_seconds": wall, "tracemalloc_peak_bytes": python_peak,
        "process_peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "canonical_outputs_sha256": _result_hash(result),
        "distance_scale": result["distance_scale"],
        "rng_state": result["rng_state"],
        "source_ids": result["sources"].tolist(),
        "stationary_source_ids": result["stationary_sources"].tolist(),
        "arrays": {key: {"dtype": np.asarray(result[key]).dtype.str,
                         "shape": list(np.asarray(result[key]).shape),
                         "sha256": hashlib.sha256(np.ascontiguousarray(result[key]).tobytes()).hexdigest()}
                   for key in ("volumes", "return", "msd", "return_se", "msd_se",
                               "stationary_return", "stationary_msd",
                               "stationary_return_se", "stationary_msd_se")}}
    Path(output_path).write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    return payload


def compare(reference_path, cached_path):
    reference = json.loads(Path(reference_path).read_text())
    cached = json.loads(Path(cached_path).read_text())
    if reference["method"] != "reference" or cached["method"] != "cached":
        raise ValueError("comparison inputs must be reference and cached outputs")
    keys = ("n", "m", "graph_file_sha256", "ordered_edges_sha256", "rng_seed_words",
            "source_ids", "stationary_source_ids", "canonical_outputs_sha256",
            "distance_scale", "rng_state", "arrays")
    failures = [key for key in keys if reference[key] != cached[key]]
    return {"status": "BYTE_EXACT_PARITY" if not failures else "PARITY_FAILURE",
            "different_fields": failures,
            "reference_seconds": reference["wall_seconds"],
            "cached_seconds": cached["wall_seconds"],
            "reference_peak_rss_kib": reference["process_peak_rss_kib"],
            "cached_peak_rss_kib": cached["process_peak_rss_kib"],
            "reference_tracemalloc_peak_bytes": reference["tracemalloc_peak_bytes"],
            "cached_tracemalloc_peak_bytes": cached["tracemalloc_peak_bytes"],
            "cached_theoretical_distance_bytes_upper_bound": cached["distance_cache_theoretical_bytes_upper_bound"],
            "source_count": cached["source_count"],
            "stationary_draw_count": cached["stationary_draw_count"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "run", "compare"))
    parser.add_argument("--graph")
    parser.add_argument("--method", choices=("reference", "cached"))
    parser.add_argument("--output")
    parser.add_argument("--reference")
    parser.add_argument("--cached")
    args = parser.parse_args()
    if args.mode == "prepare":
        result = prepare(args.graph)
    elif args.mode == "run":
        for name, value in (("--graph", args.graph), ("--method", args.method), ("--output", args.output)):
            if value is None:
                parser.error(f"{name} required in run mode")
        result = run(args.graph, args.method, args.output)
    else:
        if args.reference is None or args.cached is None:
            parser.error("--reference and --cached required in compare mode")
        result = compare(args.reference, args.cached)
        print(json.dumps(result, sort_keys=True, indent=2))
        if result["status"] != "BYTE_EXACT_PARITY":
            raise SystemExit(2)
        return
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
