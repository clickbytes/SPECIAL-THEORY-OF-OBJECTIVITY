"""Regression controls specific to the N01/D01 audit."""
import numpy as np
import pytest
from admissibility import incidence, grounded_inverse, rational_inertia, gap_check, path, cycle
from fronts import radius
from scipy.linalg import pinvh


def test_grounding_is_pseudoinverse_and_null_safe():
    _,_,norm,z=incidence(17,path(17))
    true=pinvh(norm.toarray())
    for anchor in (0,8,16):
        inverse=grounded_inverse(norm,z,anchor)
        probes=np.random.default_rng(16).normal(size=(17,4))
        assert np.allclose(inverse@probes,true@probes,rtol=1e-10,atol=1e-10)
        assert np.linalg.norm(inverse@z)<1e-12


def test_repeated_gap_full_projector_and_exact_bracket():
    result=gap_check(24,cycle(24))
    assert result["status"]=="NUMERICALLY_RESOLVED"
    assert result["gap_multiplicity"]==2
    assert result["projector_min_singular"]>1-1e-7
    assert result["exact_lower"]==(1,0) and result["exact_upper"]==(3,0)


def test_star_high_multiplicity():
    result=gap_check(32,[(0,i) for i in range(1,32)])
    assert result["gap_multiplicity"]==30
    assert result["projector_status"]=="CHECKED"
    assert result["projector_min_singular"]>1-1e-7


def test_fraction_inertia_two_coordinate_pivots():
    lap,d,*_=incidence(2,[(0,1)])
    assert rational_inertia(lap,d,0.)==(0,1)
    assert rational_inertia(lap,d,1.)==(1,0)
    assert rational_inertia(lap,d,2.)==(1,1)


def test_disconnected_and_isolated_held():
    with pytest.raises(ValueError,match="disconnected"):
        gap_check(4,[(0,1),(2,3)])
    with pytest.raises(ValueError,match="isolated"):
        gap_check(3,[(0,1)])


def test_probability_mass_quantile_differs_from_squared_field():
    # Actual symmetric heat from the endpoint of a path.
    import scaling
    edges=np.asarray(path(17))
    x0=np.eye(17)[0]
    _,degree,_,_=incidence(17,edges)
    field=scaling._advance_heat(17,edges,x0,1.)
    mass=np.sqrt(degree)*field
    dist=np.arange(17)
    assert radius(dist,mass)!=radius(dist,field**2)
