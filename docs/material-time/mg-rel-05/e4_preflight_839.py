"""Result-blind ledger coverage and synthetic E4 readout safeguards."""
import json
from itertools import product
from pathlib import Path

import numpy as np
import campaign_cached
from pilot_geometry_adapter import _condition
from pilot_geometry_review import _densification
from phase_analysis import binder, densification_edges

HERE = Path(__file__).resolve().parent


def coverage(rows):
    e4 = [r for r in rows if 'E4' in r['experiments']]
    cells = set(product(range(0, 101, 10), repeat=2)) | {(75,10), (75,25), (50,25), (25,50)}
    kernels = ('candidate', 'identity', 'balanced', 'shuffle')
    required = set(product(cells, range(201,209), (0,1), kernels))
    seen = set()
    for row in e4:
        t = row['task']
        key = ((t['q'], t['a']), t['history'], t['root'], t['kernel'])
        if (key in seen or key not in required or t['b'] != t['a']
                or t['family'] != 50 or t['grammar'] != 'TD'
                or t['match_kernel'] != ('candidate' if t['kernel']=='shuffle' else None)
                or row['kind'] != 'growth' or row['metrics'] != 'cheap' or row['gmax'] < 6):
            raise ValueError(f'invalid E4 row {key}')
        seen.add(key)
    if required != seen:
        raise ValueError(f'missing E4 rows {len(required-seen)}')
    return dict(cells=len(cells), tasks=len(seen), generations_3_to_6=len(seen)*4,
                paired_histories_per_cell=8, deterministic_boundary_cells=sum(
                    q == 100 or epsilon == 0 for q, epsilon in cells))


def summarize_cell(values):
    """Descriptive output for ordered histories 201..208 and roots 0,1."""
    x = np.asarray(values, dtype=float)
    if x.shape != (8,2) or not np.isfinite(x).all() or np.any((x < 0) | (x > 1)):
        raise ValueError('require all eight root pairs and finite active shares')
    m = 2*x-1
    means = m.mean(axis=1)
    gaps = m[:,0] - m[:,1]
    result = {}
    for name, vector in [('root0', m[:,0]), ('root1', m[:,1]),
                         ('mean', means), ('gap', gaps)]:
        constant = np.ptp(vector) == 0
        result[name] = dict(mean=float(vector.mean()),
                            variance=0. if constant else float(vector.var(ddof=1)),
                            variation='NO_VARIATION' if constant else 'VARIABLE')
        if name != 'gap':
            result[name]['binder'] = binder(vector)
    return result


def edge_fixture():
    # Order-independent ranking should cover all 110 horizontal and 110 vertical edges.
    rows = []
    for q, e, root, kernel in product(range(0,101,10), range(0,101,10), (0,1), ('candidate','shuffle')):
        task = dict(q=q, a=e, b=e, grammar='TD', kernel=kernel)
        rows.append(dict(history=201, root=root, generation=6, status='COMPUTED',
                         condition=_condition(task), active_D_share=.5, f64_10=.25))
    result = _densification(rows)
    edges = [r['edge'] for r in result['candidates']]
    overwritten = dict(rows[0], generation=3, active_D_share=.8)
    def score(data):
        return _densification(data)['selected'][0]['score']
    missing = [dict(rows[0], f64_10=None), *rows[1:]]
    try:
        _densification(missing)
        status = 'HANDLED'
    except TypeError:
        status = 'TypeError'
    return dict(expected_edges=220, actual_edges=len(edges),
                epsilon_edges=sum(a[1]!=b[1] for a,b in edges),
                g3_first=score([overwritten,*rows]), g3_last=score([*rows,overwritten]),
                missing_f64=status)


def synthetic():
    # Both differences are constant across eight paired histories.
    gap = np.array([[0.], [.08], [.08]])
    benefit = np.array([[0.], [0.], [.02]])
    legacy = densification_edges([0., .1, .2], [0.], gap, benefit)
    scaled = densification_edges([0., .1, .2], [0.], gap / .10, benefit)
    return dict(adapter=edge_fixture(), legacy_order=legacy, both_scaled_order=scaled,
                opposite_pure=summarize_cell([[0,1]]*8),
                centered=summarize_cell([[.5,.5]]*8))


if __name__ == '__main__':
    rows, release = campaign_cached.load_released_rows(HERE/'PILOT-RELEASE.json')
    print(json.dumps(dict(release=release['release_id'], coverage=coverage(rows),
                          synthetic=synthetic()), indent=2, allow_nan=False))
