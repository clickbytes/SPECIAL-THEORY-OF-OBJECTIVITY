import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import phase_analysis as p


def test_known_transition_binder_and_zero():
    assert p.binder(np.zeros(4))['status']=='UNRESOLVED'
    result=p.binder(np.array([-1.,-1.,1.,1.]))
    assert result['status']=='COMPUTED' and result['value']==pytest.approx(2/3)


def test_paired_root_and_tag_blocked():
    records=[dict(history=1,generation=3,root=0,D_count=8,n_edges=10),dict(history=1,generation=3,root=1,D_count=2,n_edges=10)]
    r=p.summarize_histories(records)
    assert r['histories'][0]['root_gap']==pytest.approx(1.2)
    assert r['histories'][0]['tag_correlation']['status']=='BLOCKED'


def test_finite_size_known_correction_and_heldout():
    n=np.array([100,200,400,800.]); y=2+3/n
    fit=p.finite_size_fit(n,y)
    assert fit['prediction']==pytest.approx(y[-1])
    assert fit['holdout_error']==pytest.approx(0)


def test_curve_crossover_control():
    assert p.cross_grammar(np.ones(5),np.ones(5)*1.02)['status']=='SUPPORTED'
    assert p.cross_grammar(np.ones(5),np.ones(5)*1.2)['status']=='REJECTED'


import pytest
