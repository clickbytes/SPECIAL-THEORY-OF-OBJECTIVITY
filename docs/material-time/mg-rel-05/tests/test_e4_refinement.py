import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from pilot_geometry_adapter import _condition
from e4_refinement import design
from confirm_holdout_plan import _e4_points


def test_released_design_random_synthetic_fields():
    # Deliberately read design metadata only. Every observable is synthetic.
    rng = np.random.default_rng(9253)
    values = rng.integers(0, 1000000, size=(11,11,8,2,4,2))/1000000
    rows = []
    for line in (HERE/'tasks.jsonl').read_text().splitlines():
        task = json.loads(line)
        if 'E4' not in task['experiments']:
            continue
        t = task['task']
        if t['q'] % 10 or t['a'] % 10:
            continue
        k = ['candidate', 'shuffle', 'identity', 'balanced'].index(t['kernel'])
        x, f = values[t['q']//10,t['a']//10,t['history']-201,t['root'],k]
        rows.append(dict(condition=_condition(t), history=t['history'], root=t['root'],
                         generation=6, experiment='E4', status='COMPUTED',
                         f64_status='COMPUTED_RAW_BASE_AND_10', active_D_share=float(x), f64_10=float(f)))
    rng.shuffle(rows)
    out = design(rows)
    g = 2*(values[:,:,:,0,0,0] - values[:,:,:,1,0,0])
    b = (values[:,:,:,:,1,1] - values[:,:,:,:,0,1]).mean(axis=-1)
    scores = [np.median(5*(abs(np.diff(g, axis=d))+abs(np.diff(b, axis=d))), axis=2)
              for d in (0,1)]
    for item in out['ranking']['candidates']:
        (q,e), (q2,e2) = item['edge_pct']
        expected = scores[int(e != e2)][q//10,e//10]
        assert abs(item['score'] - expected) < 1e-12
    assert tuple(map(tuple, out['combined_points_bp'])) == _e4_points(out['e4_densified_points_bp'])
    assert all(0 <= v <= 10000 and v % 500 == 0 for p in out['combined_points_bp'] for v in p)
