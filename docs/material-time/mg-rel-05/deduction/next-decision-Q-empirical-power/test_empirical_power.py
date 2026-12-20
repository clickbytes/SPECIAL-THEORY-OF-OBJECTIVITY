import json
from pathlib import Path
import numpy as np
import pytest
from scipy.stats import beta
from empirical_power import (HERE, alternative, conditions, exact_g1, pilot_matrix,
                             simultaneous_intervals, validate_design)

DESIGN=json.loads((HERE/"synthetic-design.json").read_text())
MATRIX=np.array(json.loads((HERE/"synthetic.json").read_text())["matrix"])


def test_weighted_bootstrap_matches_expanded():
    support=alternative(MATRIX,DESIGN)
    rng=np.random.default_rng(42)
    outer=np.array([[4,4,4,4,4,4,4,4],[1,1,1,1,1,1,13,13]])
    estimates=outer@support/32
    weights=rng.multinomial(32,outer/32,size=(10000,2))
    fast=weights@support/32
    slow=np.array([[np.repeat(support, row,axis=0).mean(axis=0) for row in batch]
                   for batch in weights])
    assert np.allclose(fast,slow,atol=1e-14)
    a=simultaneous_intervals(estimates,fast)
    b=simultaneous_intervals(estimates,slow)
    assert np.allclose(a[0],b[0],atol=1e-13)
    assert np.allclose(a[1],b[1],atol=1e-13)
    assert a[2].all() and b[2].all()


def test_mean_floor_and_interval_strictness():
    estimates=np.array([[.10,.10,0.,0.],[.099,.2,0.,0.],[.1,.2,0.,0.],[.1,.2,0.,0.]])
    lower=np.array([[.01,.01,-.09,-.09],[.01,.01,-.09,-.09],[0.,.01,-.09,-.09],[.01,.01,-.1,-.09]])
    upper=np.full((4,4),.09)
    assert conditions(estimates,lower,upper,np.ones(4,bool))[-1].tolist()==[True,False,False,False]


def test_complete_authorization_and_support_guards():
    with pytest.raises(ValueError,match="complete audited"):
        pilot_matrix({})
    with pytest.raises(ValueError,match="nonpositive"):
        alternative(np.zeros((8,4)),DESIGN)
    with pytest.raises(ValueError,match="impossible"):
        alternative(MATRIX,{**DESIGN,"sd_inflation":100.})
    with pytest.raises(ValueError,match="strictly over"):
        validate_design({**DESIGN,"h2_effect":[.1,.2]})
    with pytest.raises(ValueError,match="replicates"):
        validate_design({**DESIGN,"inner_replicates":100})


def test_exact_g1_threshold():
    k,_=exact_g1(99,DESIGN["g1_probability"])
    assert beta.ppf(.05/12,k,99-k+1)>2/3
    assert beta.ppf(.05/12,k-1,99-k+2)<=2/3
