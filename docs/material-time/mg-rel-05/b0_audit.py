"""Audit the measured B0 scratch matrix. No campaign reads or writes."""
import json
import math
import statistics
import sys
from itertools import product
from pathlib import Path


def check(condition, key):
    if not condition:
        raise ValueError(f'failed B0 check {key}')


def audit(path):
    with path.open() as stream:
        env = json.loads(next(stream))
        runs = [json.loads(line) for line in stream]
    check(env['namespace'] == 0xB0839A1, 'namespace')
    rows = {}
    for run in runs:
        for row in run['rows']:
            key = (run['grammar'], run['root'], row['g'], row['tag'], run['repeat'], run['mode'])
            check(key not in rows, key)
            rows[key] = row
    summary = dict(pairs=0, unique_graphs=0, reference_failed=[], reference_missing_null=[],
                   reference_gap_disagreement=[], fast_dense_max_relative_error=0,
                   fast_max_residual=0)
    graphs = set()
    for grammar, root, g, tag in product(['TD', 'B'], range(2), [3, 4], ['base', '10']):
        key = (grammar, root, g, tag)
        original = rows[key + (0, 'reference')]
        graphs.add(original['graph'])
        for repeat in range(2):
            pair = key + (repeat,)
            ref, fast = [rows[pair + (mode,)] for mode in ('reference', 'fast')]
            for sample in ref, fast:
                check(sample['digest'] == original['digest'], pair)
                check(sample['graph'] == original['graph'], pair)
                check(sample['growth'] == 'COMPUTED', pair)
                check(sample['metadata'] == ('VERIFIED' if tag == 'base' else 'BLOCKED_TRANSFER'), pair)
                check(sample['event'] == 'BLOCKED_COST_NOT_RELEASED', pair)
            fg, rg = fast['gap'], ref['gap']
            for result in fg, fg['crosscheck']:
                check(result['status'] == 'COMPUTED', pair)
                check(abs(result['eigenvalues'][0]) < 1e-12, pair)
                check(max(result['residuals']) < min(1e-10, result['gap'] * 1e-4), pair)
                check(math.isclose(fg['gap'], result['gap'], rel_tol=1e-7), pair)
                summary['fast_max_residual'] = max(summary['fast_max_residual'], *result['residuals'])
            truth = fg['gap']
            if g == 3:
                truth = fast['dense_gap']
                check(math.isclose(ref['dense_gap'], truth, rel_tol=1e-10), pair)
                err = abs(fg['gap'] / truth - 1)
                check(err < 1e-7, pair)
                summary['fast_dense_max_relative_error'] = max(summary['fast_dense_max_relative_error'], err)
            if rg['status'] != 'COMPUTED':
                summary['reference_failed'].append(pair)
            else:
                if abs(rg['eigenvalues'][0]) >= 1e-12:
                    summary['reference_missing_null'].append(pair)
                if not math.isclose(rg['gap'], truth, rel_tol=1e-5):
                    summary['reference_gap_disagreement'].append(pair)
            summary['pairs'] += 1
    check(len(rows) == 64 and len(runs) == 16, 'matrix')
    summary['unique_graphs'] = len(graphs)
    for mode in ('reference', 'fast'):
        subset = [r for r in runs if r['mode'] == mode]
        summary[mode] = dict(peak_kib=max(r['peak_kib'] for r in subset),
                             bytes_max=max(r['bytes'] for r in subset),
                             median_job_seconds=statistics.median(
                                 row['seconds'] for run in subset for row in run['rows']))
    return summary


if __name__ == '__main__':
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
