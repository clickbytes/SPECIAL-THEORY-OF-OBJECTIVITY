from pathlib import Path
import sys
import json
import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from block_check import check
from compare import compare


@pytest.mark.parametrize('cycle', [False, True])
def test_gap_known(cycle):
    n = 64
    edges = [(i, i+1) for i in range(n-1)]
    if cycle:
        edges.append((n-1, 0))
    observed = check(n,np.asarray(edges))
    assert observed['residual'] < 1e-11
    expected = 1 - np.cos(2*np.pi/n if cycle else np.pi/(n-1))
    assert observed['ritz'][0] == pytest.approx(expected, rel=1e-8)


def test_archived_g7_crosscheck():
    assert compare()['pairs'] == 20
    for run in json.loads((HERE/'wave1.json').read_text())['runs']:
        archive = json.loads((HERE/(run['grammar']+'.json')).read_text())
        rows = [r for r in run['rows'] if r['g'] == 7]
        assert len(rows) == 2
        for row in rows:
            other = archive[row['tag']]
            assert other['passed'] and other['graph'] == row['graph']
            assert other['constant_overlap'] < 1e-10
            assert other['residual'] < 1e-11
            assert abs(other['ritz'][0]/row['gap']['gap']-1) < 1e-7
