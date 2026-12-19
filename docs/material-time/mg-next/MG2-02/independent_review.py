"""Coordinator's independent scalar check of the recorded partitions."""
from pathlib import Path
from itertools import product
from math import exp, fsum
import json

HERE = Path(__file__).resolve().parent
GADGETS = {
    'D': [(0, 2), (2, 3), (3, 5), (2, 4), (4, 5), (5, 1)],
    'T': [(0, 2), (2, 1), (2, 3), (3, 4), (4, 5), (5, 3)],
}
STATES = list(product((-1, 1), repeat=2))


def partition(terminals, edges, beta, interaction):
    terms = []
    for interior in product(STATES, repeat=4):
        spins = (*terminals, *interior)
        energy = 0
        for i, j in edges:
            s = spins[i][0] != spins[j][0]
            t = spins[i][1] != spins[j][1]
            energy += 2*s + 8*t + interaction*s*t
        terms.append(exp(-beta*energy))
    return fsum(terms)


if __name__ == '__main__':
    rows = json.loads((HERE / 'results.json').read_text())['realizations']
    error = 0
    for row in rows:
        terminals = tuple(map(tuple, row['terminals']))
        for name, edges in GADGETS.items():
            z = partition(terminals, edges, row['beta'], row['lambda'])
            error = max(error, abs(z - row['Z_' + name])/z)
    assert error < 1e-10
    result = {
        'cells': 2*len(rows),
        'max_relative_partition_error': error,
        'gaussian_analytic': {
            'D': {'resistance': 3, 'determinant': 12},
            'T': {'resistance': 2, 'determinant': 6},
        },
    }
    (HERE / 'independent-review-results.json').write_text(json.dumps(result, indent=2)+'\n')
