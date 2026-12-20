"""E4-R01 analysis-only proposal. Strict single-slice input, no file access."""
from fractions import Fraction
from itertools import product
from statistics import median

GRID = tuple(range(0, 101, 10))
HISTORIES = tuple(range(201, 209))
ARMS = ('candidate', 'shuffle', 'identity', 'balanced')


def _fraction(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 1:
        raise ValueError('missing or invalid bounded observable')
    return Fraction(str(value))


def rank_edges(records):
    """Require the full regular g6 TD grid in normalized adapter schema."""
    expected = set(product(GRID, GRID, HISTORIES, (0,1), ARMS))
    cells = {}
    for row in records:
        c = row['condition']
        q, e = c['q'], c['epsilon']
        key = q, e, row['history'], row['root'], c['kernel']
        if (key not in expected or key in cells or c['a'] != e or c['b'] != e
                or c['grammar'] != 'A' or c['schedule'] != 'uniform_edge'
                or c['initial_graph'] != 'single_edge' or row['generation'] != 6
                or row['experiment'] != 'E4' or row['status'] != 'COMPUTED'
                or row['f64_status'] != 'COMPUTED_RAW_BASE_AND_10'):
            raise ValueError(f'unexpected, duplicate or unverified record {key}')
        cells[key] = (_fraction(row['active_D_share']), _fraction(row['f64_10']))
    if expected != cells.keys():
        raise ValueError(f'incomplete regular grid, missing {len(expected-cells.keys())} rows')

    def observables(node, history):
        key = (*node, history)
        m = [2*cells[key+(root, 'candidate')][0]-1 for root in (0,1)]
        benefit = sum(cells[key+(root, 'shuffle')][1]-cells[key+(root, 'candidate')][1]
                      for root in (0,1))/2
        return m[0]-m[1], benefit

    candidates = []
    for left in product(GRID, repeat=2):
        q, e = left
        for right in ((q,e+10),(q+10,e)):
            if max(right)>100:
                continue
            scores = []
            for h in HISTORIES:
                g0,b0 = observables(left,h)
                g1,b1 = observables(right,h)
                scores.append(median((10*abs(g1-g0),10*abs(b1-b0))))
            candidates.append((median(scores), left, right, scores))
    candidates.sort(key=lambda t:(-t[0],t[1],t[2]))
    rows = [dict(edge_pct=[list(a),list(b)],score=float(score),exact_score=str(score),
                 by_history=list(map(float,scores))) for score,a,b,scores in candidates]
    return dict(status='PROPOSAL_ONLY', histories=list(HISTORIES), candidates=rows,
                selected=rows[:2])
