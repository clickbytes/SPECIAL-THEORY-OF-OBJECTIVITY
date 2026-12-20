"""Tests for the paired denominator, ties and decision rule."""
import json
from pathlib import Path
import sys
import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from recovery04.analysis import infer, analyze


def test_ties_and_cancelling_roots():
    x = np.ones((32,2,5))
    x[:,1,:] = -1
    assert all(r['decision']=='unresolved' and r['holm']==1 and r['ratio']==1
               for r in infer(x).values())


def test_large_paired_effect():
    x = np.log(2)*np.ones((32,2,5))
    x[:,:,2] *= -1
    stats = infer(x)
    assert stats['local/control']['decision']=='decrease'
    assert stats['far/local']['decision']=='increase'
    assert stats['far/local']['ratio']==pytest.approx(2)


def test_require_full_histories():
    with pytest.raises(ValueError):
        infer(np.ones((31,2,5)))
    with pytest.raises(ValueError):
        analyze([])


def test_reproduction_and_invalid_arms():
    rows = json.loads((HERE/'observations.json').read_text())
    actual = analyze(rows)
    expected = json.loads((HERE/'analysis.json').read_text())
    expected.pop('input_sha256')
    assert actual == expected
    with pytest.raises(ValueError):
        analyze(rows+[rows[0]])
    rows[0]['gap_diagnostic']['status']='FAILED'
    with pytest.raises(ValueError):
        analyze(rows)
