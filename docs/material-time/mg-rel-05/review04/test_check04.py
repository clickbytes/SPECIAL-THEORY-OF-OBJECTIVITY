import numpy as np
import pytest
from check04 import gap, adj, eligible
from stats04 import assess


@pytest.mark.parametrize('cycle', [False,True])
def test_known_normalized_gap(cycle):
    n = 64
    edges = [(i,i+1) for i in range(n-1)]
    if cycle:
        edges.append((n-1,0))
    value, residual, _ = gap(adj(np.asarray(edges),n))
    expected = 1-np.cos(2*np.pi/n if cycle else np.pi/(n-1))
    assert value == pytest.approx(expected,rel=1e-9)
    assert residual<1e-11


def test_reject_incomplete():
    with pytest.raises(AssertionError):
        eligible(np.array([(0,1),(2,3)]),'local',np.zeros((4,4)),[(0,1,0)])


def test_ties_and_pairing():
    x = np.zeros((32,2,5))
    x[:,0,0]=1.
    x[:,1,0]=-1.
    x[:,:,1]=.1
    x[:,:,2]=-.1
    result = assess(x)
    assert result[0]['raw']==result[0]['holm']==1
    assert [r['shifted'] for r in result] == [False,True,True,False,False]
    assert result[1]['holm']==result[2]['holm']==pytest.approx(5/100001,rel=1e-14)
