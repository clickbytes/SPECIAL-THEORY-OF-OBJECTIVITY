import numpy as np
import pytest
from feedback import compare, cancellation, neighbor_bits, first_change


def test_graph_equality_ignores_order_and_orientation():
    x = dict(slots=[0], tags=np.array([0,0]), births=np.array([0]),edges=np.array([[0,1],[1,2]]))
    y = dict(x, edges=x['edges'][::-1,::-1])
    row = compare(x,y,x,.01,.01)
    assert row['lost_edges']==0 and row['slot_edges_changed']==2
    with pytest.raises(AssertionError):
        compare(x,y,x,.01,.02)
    with pytest.raises(AssertionError):
        compare(x,dict(y,slots=[1]),x,.01,.01)
    with pytest.raises(AssertionError):
        compare(x,dict(y,births=np.array([1])),x,.01,.01)


def test_two_kinds_of_cancellation():
    r=cancellation(np.array([[1.,-1.],[2.,2.],[-2.,-2.]]))
    assert r['cancelled_within']==pytest.approx(.2)
    assert r['cancelled_across']==pytest.approx(.8)
    assert cancellation(np.zeros((2,2)))['cancelled_across'] is None


def test_rank_changes_at_constant_probability():
    tags=np.array([0,1,0])
    edges=np.array([[0,1],[0,2],[1,3]])
    assert neighbor_bits(edges,tags,0)=='10'
    assert neighbor_bits(edges[[0,2,1]],tags,0)=='01'
    assert first_change(None,None,None,None,None)==(None,'','')
