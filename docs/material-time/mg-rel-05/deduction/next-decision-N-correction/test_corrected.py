import numpy as np
import pytest
from corrected import probability,arrivals,propagate,uniform_vertex
from check import checks


def test_exact_and_legacy_control_battery():
    rows=checks()
    assert len(rows["rows"])==54
    assert min(rows["minimum_step_halving_ratio"].values())>=3.5


def test_mass_and_nonnegativity_rejections():
    degree=np.ones(2)
    for field in ([.4,.4],[1.01,-.01],[np.nan,1.]):
        with pytest.raises(ValueError):
            probability(field,degree,1.)
    weights,check=probability([1.+1e-13,-1e-13],degree,1.)
    assert weights.tolist()==[1.,0.]
    assert check["clipped_negative_mass"]==1e-13
    with pytest.raises(ValueError):
        probability([1.,0.],[1.,0.],1.)


def test_arrival_initial_and_right_censoring():
    row=arrivals([0.,.5,1.],[[1.,0.,0.],[.8,.4,0.],[.6,.5,.1]],thresholds=(.2,))[0]
    assert row["intervals"][0]==dict(lower_time=0.,upper_time=0.,count=1)
    assert row["intervals"][1]==dict(lower_time=0.,upper_time=.5,count=1)
    assert row["censored"]==1 and row["right_censor_time"]==1.


def test_invalid_graph_and_grid():
    for n,edges in ((3,[(0,1)]),(4,[(0,1),(2,3)]),(2,[(0,1),(0,1)])):
        with pytest.raises(ValueError):
            propagate(n,edges,[1])
    with pytest.raises(ValueError):
        propagate(2,[(0,1)],[1],times=(.3,))
    with pytest.raises(ValueError):
        propagate(2,[(0,1)],[1],times=(2.,),kappas=(4.,),dts=(2.,))


def test_seeded_source_not_first_linspace():
    result,_=propagate(17,[(i,i+1) for i in range(16)],[13])
    assert result["sources"]["uniform"]["source_vertex"]==uniform_vertex(17,[13])
    assert result["source_override"] is False
    assert result["sources"]["uniform"]["source_vertex"]!=0
