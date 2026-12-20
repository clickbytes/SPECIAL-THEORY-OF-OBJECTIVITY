"""Small fit controls and split checks independent of hidden scores."""
import json
import numpy as np
from stats import HERE,fit


def test_constant_curve_is_unidentified():
    x = np.ones((3,2,61,4))
    z = fit(x,x[:,:,20])
    assert z['index']==20 and z['factor']==1 and not z['identified']


def test_grid_tie_prefers_closer_then_smaller():
    x = np.ones((3,2,61,4))
    y = np.full((3,2,4),2.)
    x[:,:,19] = x[:,:,21] = x[:,:,35] = 2.
    result = fit(x,y)
    assert result['index']==19 and not result['identified']


def test_grid_endpoint_and_identifiability():
    x = np.ones((3,2,61,4))
    y = np.full((3,2,4),2.)
    x[:,:,60] = 2.
    assert not fit(x,y)['identified']
    x[:,:,60] = 1.
    x[:,:,40] = 2.
    assert fit(x,y)['identified'] and fit(x,y)['factor']==1.5


def test_frozen_sources_and_calibration():
    checks = json.loads((HERE/'synthetic.json').read_text())
    assert checks['entropy_vectors']==256 and checks['bootstrap_separate']
    assert len(checks['fixtures'])==8
    for row in checks['fixtures']:
        assert row['dense_error']<1e-12 and row['original_error']<1e-12


def test_locked_training_output():
    check = json.loads((HERE/'train-check.json').read_text())
    assert check['n']==32 and len(check['factors'])==6
    assert check['max_train_difference']<1e-12
    assert all(r['identified'] and r['factor']==1 for r in check['factors'].values())
