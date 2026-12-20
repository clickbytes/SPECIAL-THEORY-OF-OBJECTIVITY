"""Time the walk bundle in a fresh process on the preserved scratch TD graph."""
import argparse
import json
import time
from pathlib import Path

import numpy as np

import scaling
import scaling_exact_optimizations as opt
from benchmark_scaling_exact_g7_scratch import _result_hash, sha256_file


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('method', choices=('reference', 'cached'))
    method = parser.parse_args().method
    root = Path(__file__).parent / 'scratch-probe-benchmark'
    manifest = json.loads((root / 'manifest.json').read_text())
    graph = root / 'artifacts/g7-base.npz'
    expected = next(row['sha256'] for row in manifest['files'] if root / row['path'] == graph)
    if sha256_file(graph) != expected:
        raise ValueError('scratch snapshot hash mismatch')
    with np.load(graph, allow_pickle=False) as snapshot:
        n = int(snapshot['n'].item())
        adj = scaling._adjacency(n, snapshot['edges'])
    rng = np.random.default_rng([0xE705A11, n, 77])
    run = opt.reference_walk_bundle if method == 'reference' else opt.cached_walk_bundle
    start = time.perf_counter()
    result = run(n, adj, rng)
    seconds = time.perf_counter() - start
    peak = next(line for line in Path('/proc/self/status').read_text().splitlines()
                if line.startswith('VmHWM:'))
    print(json.dumps(dict(method=method, seconds=seconds, peak_kib=int(peak.split()[1]),
                          snapshot=expected, digest=_result_hash(result))))


if __name__ == '__main__':
    main()
