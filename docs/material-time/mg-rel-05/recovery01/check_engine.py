"""Cross-check Engine 08 on every archived REC01 trial under the documented cap."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from engine08.verified import verified_gap, VERSION

if __name__ == '__main__':
    rows = json.loads((HERE/'observations.json').read_text())
    checks = {}
    with np.load(HERE/'snapshots.npz', allow_pickle=False) as archive:
        for r in rows:
            key = 'h{history}_r{root}_g{g}_{arm}'.format(**r)
            edges = archive[key+'_edges']
            assert hashlib.sha256(edges.tobytes()).hexdigest() == r['edges_sha256']
            outcome = verified_gap(r['n'], edges)
            assert outcome['status'] == 'COMPUTED', (key, outcome)
            outcome['relative_difference'] = abs(outcome['gap']/r['gap']-1)
            assert outcome['relative_difference'] < 1e-7
            checks[key] = outcome
    assert len(checks) == 240
    print(len(checks), max(v['relative_difference'] for v in checks.values()))
    (HERE/'engine-check.json').write_text(json.dumps(dict(version=VERSION, checks=checks),
                                                      sort_keys=True, allow_nan=False)+'\n')
