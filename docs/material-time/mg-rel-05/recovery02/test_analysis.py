import json
from pathlib import Path
import sys
import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from recovery01 import analyze as a
from recovery02 import run as b
from recovery03 import run_marginal as c


def test_analysis_controls():
    stats, verdict = a.inference(np.zeros((8,2,4)))
    assert all(v['holm']==1 for v in stats.values())
    assert set(verdict.values()) == {'RECOVERY_NOT_ESTABLISHED'}
    _, verdict = a.inference(-np.ones((8,2,4)))
    assert set(verdict.values()) == {'RECOVERY_SIGNAL'}


@pytest.mark.parametrize('func', [a.analyze,b.analyze,c.analyze])
def test_fail_closed(func):
    with pytest.raises(ValueError):
        func([])


@pytest.mark.parametrize('module', [a,b,c])
def test_recorded(module):
    rows = json.loads((module.HERE/'observations.json').read_text())
    report = json.loads((module.HERE/'analysis.json').read_text())
    report.pop('input_sha256',None)
    assert json.loads(json.dumps(module.analyze(rows))) == report
    with pytest.raises(ValueError):
        module.analyze(rows+[rows[-1]])
