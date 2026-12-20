"""Regression cases for guarded, isolated v2 reduction."""
import json
import numpy as np
import pytest
from guard import GuardedReducer,checked
from small import HERE,Q,exact,expand,matrices


@pytest.fixture(scope='module')
def reducer(tmp_path_factory):
    return GuardedReducer(Q/'elimination.cpp',tmp_path_factory.mktemp('compile'))


@pytest.mark.parametrize('t,true_count',[(0.4226497308103741,1),(1.5773502691896257,4)])
def test_d_guard(t,true_count,reducer):
    graph = expand([0],[1])[-1]
    a,d,_ = matrices(graph)
    assert exact(a,d,t)==(true_count,0)
    # D has eigenvalues 0,1±1/sqrt(3),1,1,2. Check exact binary threshold.
    p,q = t.as_integer_ratio()
    assert (3*(p-q)**2>q*q)==(t<1)
    answer,pivot = reducer.count([0],[1],0,[[0,1]],t)
    assert answer is None and pivot<1e-12


def test_repeated_level(reducer):
    a,d,_ = matrices(expand([0],[1])[-1])
    assert exact(a,d,1.)==(2,2)
    assert reducer.count([0],[1],0,[[0,1]],1.)[0] is None
    assert reducer.count([0],[1],0,[[0,1]],.99)[0]==2
    assert reducer.count([0],[1],0,[[0,1]],1.01)[0]==4


def test_shape_and_bounds():
    for s,b,c,e,t in [
        ([0,1],[0],0,[[0,1]],1.),([0],[2],0,[[0,1]],1.),
        ([1],[1],0,[[0,1]],1.),([0],[1],1,[[0,1]],1.),
        ([0],[1],0,[[1,1]],1.),([0],[1],0,[[0,1]],np.nan),
        ([0],[1],0,[[0,1]],-1.),([0],[1],0,[[0,999]],.5),
        ([0],[1],0,[[0,1]],np.inf)]:
        with pytest.raises(ValueError):
            checked(s,b,c,e,t)


def test_archived_evidence():
    v1 = json.loads((HERE/'small.json').read_text())
    v2 = json.loads((HERE/'v2-small.json').read_text())
    assert v1['cases']['graphs']==528 and v1['cases']==v2['cases']
    assert v1['grid']==v2['grid']
    assert sum(len(row['mismatches']) for row in v1['near_poles'])==2
    assert not v2['errors'] and not any(r['mismatches'] for r in v2['near_poles'])
    large = json.loads((HERE/'v2-large.json').read_text())
    assert len(large['checks'])==168 and len(large['reruns'])==4 and not large['failures']


def test_upper_endpoint_cannot_count_k2(reducer,tmp_path):
    from small import Reducer
    old = Reducer(Q/'elimination.cpp',tmp_path)
    inputs = (np.array([],np.int32),np.array([],np.uint8),0,np.array([[0,1]]))
    result = old.gap(*inputs)
    assert result['upper']==2.
    assert old.count(*inputs,2.)[0] is None
    with pytest.raises(ArithmeticError,match='upper endpoint'):
        reducer.gap(*inputs)


def test_block_regression(tmp_path):
    from pivot import BlockReducer
    block = BlockReducer(Q/'elimination.cpp',tmp_path)
    for t in (0.4226497308103741,1.5773502691896257):
        assert block.count([0],[1],0,[[0,1]],t)[0] is None
    status = json.loads((HERE/'v3-small.json').read_text())
    assert not status['errors'] and not status['answered_singular']
    assert status['grid']['regular_held']==8
    assert status['grid']['singular_held']==4392
    assert not any(r['mismatches'] for r in status['near_poles'])
