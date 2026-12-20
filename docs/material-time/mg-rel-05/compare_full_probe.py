"""Check scratch parity and collect fresh, separate-process benchmark outputs."""
import argparse
import json
import platform
from pathlib import Path

import numpy as np
import scipy

from benchmark_full_probe import FIXTURE, digest


def compare(folder):
    archive, = FIXTURE.rglob('g7-probe-base.json')
    record = json.loads(archive.read_text())
    original = record['E6'].pop('relaxation')
    result = dict(archived_g7=digest(record), archived_relaxation=original,
                  python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                  pairs=[])
    for g in (5, 6, 7):
        pair = {}
        for prefix, mode in [('ref', 'reference'), ('fast', 'fast')]:
            row = json.loads((folder / f'mg5{prefix}{g}.json').read_text())
            if (row['generation'] != g or row['mode'] != mode or row['metadata'] != 'VERIFIED'
                    or row['event_status'] != 'BLOCKED_COST_NOT_RELEASED'):
                raise ValueError(f'wrong input for {mode} g{g}')
            pair[mode] = row
        ref, fast = pair['reference'], pair['fast']
        checksum = fast['other_fields_sha256']
        if checksum != ref['other_fields_sha256'] or (g == 7 and checksum != result['archived_g7']):
            raise ValueError(f'non-relaxation mismatch at g{g}')
        gap = fast['relaxation']
        if gap['status'] != 'COMPUTED' or gap['crosscheck']['status'] != 'COMPUTED':
            raise ValueError(f'unverified gap at g{g}')
        if ref['relaxation']['status'] == 'COMPUTED':
            if not np.isclose(ref['relaxation']['gap'], gap['gap'], rtol=1e-5, atol=0):
                raise ValueError(f'reference gap mismatch at g{g}')
        pair['speedup'] = ref['seconds'] / fast['seconds']
        def remaining(row):
            return row['seconds'] - row['stages']['_relaxation']['seconds']
        pair['speedup_excluding_relaxation'] = remaining(ref) / remaining(fast)
        result['pairs'].append(pair)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    print(json.dumps(compare(parser.parse_args().folder), indent=2, allow_nan=False))
