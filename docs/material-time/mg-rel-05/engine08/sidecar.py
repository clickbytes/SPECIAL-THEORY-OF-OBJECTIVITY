"""Reconcile the paired scratch inputs into an immutable experiment receipt."""
from collections import Counter
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import tempfile
import sys
import os

import numpy
import scipy
from verified import VERSION, SHIFTS

HERE = Path(__file__).resolve().parent
SOURCES = ['sidecar.py', 'pair.py', 'verified.py', '../scaling.py', '../probe_acceleration.py',
           '../scaling_exact_optimizations.py', '../b0_transfer.py', '../benchmark_full_probe.py',
           '../runner.py', '../mechanisms.py', '../campaign.py']


def sha(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def validate_gap(gap):
    g = gap['gap']
    if (gap['version'] != VERSION or gap['status'] != 'COMPUTED'
            or not math.isfinite(g) or not g > 1e-12
            or not math.isclose(gap['relaxation_time']*g, 1, rel_tol=1e-12)
            or not 0 <= gap['analytic_null_residual'] < 1e-12
            or len(gap['solves']) != 2):
        raise ValueError('incomplete gap')
    for s, (shift, seed) in zip(gap['solves'], SHIFTS):
        zero, positive = s['eigenvalues']
        r0, r1 = s['residuals']
        if not (s['status'] == 'COMPUTED' and s['sigma'] == shift and s['seed'] == seed
                and s['gap'] == positive and math.isclose(g, positive, rel_tol=1e-7)
                and abs(zero) < min(1e-12, positive*1e-4)
                and abs(1-s['null_alignment']) < 1e-10
                and 0 <= s['leakage'] < 1e-8 and 0 <= s['orthogonality_error'] < 1e-10
                and all(0 <= r < min(1e-10, positive*1e-4) for r in (r0,r1))):
            raise ValueError('shift audit failed')


def cells(blob, mode):
    index = {}
    if len(blob['runs']) != 2:
        raise ValueError('expected two workers')
    for run in blob['runs']:
        if run['mode'] != mode or run['repeat'] != 0 or len(run['rows']) != 8:
            raise ValueError('wrong worker')
        for row in run['rows']:
            key = (run['grammar'], run['root'], row['g'], row['tag'])
            if key in index:
                raise ValueError('duplicate cell')
            index[key] = row
    if set(index) != {(grammar,root,g,tag) for (grammar,root),g,tag in
                      itertools.product([('TD',0),('B',1)],range(3,7),('base','10'))}:
        raise ValueError('wrong grid')
    return index


def receipt(folder):
    files = [folder / f'{mode}.json' for mode in ('reference','fast')]
    blobs = [json.loads(p.read_bytes()) for p in files]
    ref, fast = [cells(blob, mode) for blob, mode in zip(blobs, ('reference','fast'))]
    rows = []
    for key in sorted(ref):
        a,b = ref[key],fast[key]
        if (any(a[k] != b[k] for k in ('graph','digest','metadata','growth','event'))
                or a['growth'] != 'COMPUTED' or a['event'] != 'BLOCKED_COST_NOT_RELEASED'
                or a['metadata'] != ('VERIFIED' if key[-1]=='base' else 'BLOCKED_TRANSFER')):
            raise ValueError(f'parity failure {key}')
        validate_gap(b['gap'])
        g = b['gap']['gap']
        if b['g'] == 3 and not math.isclose(g, a['dense_gap'], rel_tol=1e-8):
            raise ValueError(f'dense mismatch {key}')
        status = a['gap']['status']
        if status == 'COMPUTED':
            if abs(a['gap']['eigenvalues'][0]) >= 1e-12:
                status = 'MISSING_NULL'
            elif not math.isclose(a['gap']['gap'], g, rel_tol=1e-5):
                status = 'DISAGREEMENT'
        rows.append(dict(key=key, snapshot=a['graph'], edge_sha256=b['gap']['edge_sha256'],
                         non_gap_sha256=b['digest'], reference=status, fast_gap=g,
                         probe_speedup=a['seconds']/b['seconds']))
    return dict(schema='engine08.scratch.v1', solver=VERSION, namespace=0xB0839A1,
                scope='scratch_only', python=platform.python_version(), numpy=numpy.__version__,
                scipy=scipy.__version__, input_sha256={f.name:sha(f) for f in files},
                code_sha256={s:sha(HERE/s) for s in SOURCES}, rows=rows,
                wall_ratio=blobs[0]['wall_s']/blobs[1]['wall_s'],
                reference_counts=dict(Counter(r['reference'] for r in rows)))


def publish(folder):
    content = (json.dumps(receipt(folder), indent=2, allow_nan=False, sort_keys=True)+'\n').encode()
    target = folder / 'receipt.json'
    with tempfile.NamedTemporaryFile(dir=folder) as temp:
        temp.write(content)
        temp.flush()
        os.fsync(temp.fileno())
        try:
            os.link(temp.name, target)
        except FileExistsError:
            if target.read_bytes() != content:
                raise ValueError('conflicting receipt, use a fresh directory')
    return sha(target)


if __name__ == '__main__':
    print(publish(Path(sys.argv[1])))
