import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import check05 as check


@pytest.fixture(scope='module')
def history():
    streams=[check.draw(901,i) for i in range(6)]
    net=check.Network(0)
    for t in range(43):
        i=int(streams[0].integers(1+5*t))
        bit=net.branch(i,*(s.random() for s in streams[1:4]))[1]
        net.change(i,bit)
    dist=check.distances(np.asarray(net.edges))
    groups,_,_=check.first_feasible(net.edges,dist,streams[5])
    return net.edges,groups


def test_reconstruct(history):
    original,groups=history
    changed,hist=check.reconstruct(original,groups)
    assert len(hist['local'])==len(hist['far'])==20
    assert min(hist['far'])>=10
    assert max(hist['local'])<=4
    local=[i for i,e in enumerate(changed['local']) if original[i]!=e]
    far=[i for i,e in enumerate(changed['far']) if original[i]!=e]
    assert local==far and len(local)==20


def test_repeat_slots(history):
    original,groups=history
    with pytest.raises(AssertionError):
        check.reconstruct(original,groups[:4]+[groups[0]])


def test_same_arm(history):
    original,groups=history
    a,b,c,d=groups[0][0]
    with pytest.raises(AssertionError):
        check.reconstruct(original,[([a,b,c,d],[b,a,d,c])]+groups[1:])
