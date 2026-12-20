"""Audit materialized pilot readouts with scalar identity and sign enumeration checks."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
import math
from pathlib import Path


def check(directory, label):
    def read(prefix):
        return json.loads((directory / (prefix + label + '.json')).read_bytes())

    raw = read('')
    identity = read('e2-identity-')
    h3 = read('e3-h3-')
    digest = hashlib.sha256((directory / (label + '.json')).read_bytes()).hexdigest()
    assert digest == identity['input_bundle_sha256'] == h3['source_sha256']
    tasks = {item['id']: item['task'] for item in raw['tasks']}
    rows = {(row['task_id'], row['generation']): row for row in raw['rows']}
    assert len(tasks) == 656 and len(rows) == 3280
    verified = Counter()
    for (key, g), row in rows.items():
        if row['status'] != 'COMPUTED':
            continue
        assert row['metadata_verification_status'] == 'VERIFIED'
        verified['metadata'] += 1
        if tasks[key]['kernel'] in ('shuffle', 'age_shuffle'):
            assert row['matched_sequence_validation'] == 'VERIFIED'
            verified['shuffle'] += 1
    for group in identity['groups']:
        for item in group['history_rows']:
            if item['status'] != 'COMPUTED':
                continue
            key = item['task_id']
            row = rows[key, group['generation']]
            task = tasks[key]
            assert task['kernel'] == 'identity' and task['q'] == 50
            a, b = task['a'] / 100, task['b'] / 100
            x = task['root']
            # Iterate the conditional expectation directly without the product formula.
            for edges in range(1, row['M'], 5):
                x += 3 * (a * (1 - x) - b * x) / (edges + 5)
            assert math.isclose(x, item['expected'], rel_tol=0, abs_tol=1e-11)
            assert abs(row['active_D_share'] - x - item['residual']) < 1e-11
            verified['identity'] += 1
    arm = {(r['kernel'], r['root'], r['generation'], r['history']): r
           for r in h3['raw_records'] if r['kernel'] in ('plus', 'minus') and r['status'] == 'COMPUTED'}
    primary, = [v for k, v in h3['families'].items() if k.startswith('H3 primary')]
    for name, result in primary['contrasts'].items():
        metric, root, generation = name.split(':')[-3:]
        field = 'active_D_share' if metric == 'active_fraction' else metric
        lookup = (int(root[1:]), int(generation[1:]))
        values = {h: arm['plus', *lookup, h][field] - arm['minus', *lookup, h][field]
                  for h in range(201, 209) if ('plus', *lookup, h) in arm and ('minus', *lookup, h) in arm}
        n = len(values)
        observed = abs(math.fsum(values.values()))
        extreme = sum(abs(math.fsum(s * v for s, v in zip(signs, values.values()))) >= observed - n * 1e-14
                      for signs in product([-1, 1], repeat=n))
        assert extreme / (2 ** n) == result['exact_two_sided_signflip_p']
        complete = primary['bootstrap']['complete_histories']
        assert abs(math.fsum(values[h] for h in complete) / len(complete) - result['estimate']) < 1e-12
        verified['primary'] += 1
    assert verified['primary'] == 20
    print(label, digest, dict(verified))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('label')
    parser.add_argument('--directory', type=Path, default=Path(__file__).parent / 'e2-e3-readout')
    args = parser.parse_args()
    check(args.directory, args.label)
