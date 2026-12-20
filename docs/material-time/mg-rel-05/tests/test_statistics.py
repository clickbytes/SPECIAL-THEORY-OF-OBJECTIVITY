import numpy as np
import pytest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import mg5_stats as stats

def test_exact_one_sided_cp_known_values_and_edges():
    assert stats.clopper_pearson_lower(0, 10) == 0
    assert stats.clopper_pearson_lower(10, 10) == pytest.approx(.05**.1)
    assert stats.clopper_pearson_lower(8, 10) == pytest.approx(.4930987, abs=1e-6)

def test_block_bootstrap_keeps_columns_paired_and_marks_missing():
    x=np.array([[1,2],[2,4],[3,6],[4,8],[np.nan,10.]])
    r=stats.paired_block_bootstrap(x,replicates=10_000,seed=11)
    assert r.complete_blocks == 4 and r.missing_blocks == 1
    assert r.estimate[1] == pytest.approx(2*r.estimate[0])
    assert r.lower[1] == pytest.approx(2*r.lower[0])
    assert r.upper[1] == pytest.approx(2*r.upper[0])
    with pytest.raises(ValueError): stats.paired_block_bootstrap(x,replicates=9999)

def test_holm_and_containment():
    assert np.allclose(stats.holm_adjust([.01,.04,.03]),[.03,.06,.06])
    assert stats.equivalence_by_containment(-.09,.08,.10)
    assert not stats.equivalence_by_containment(-.10,.08,.10)

def test_power_interface_keeps_minimums_and_unknown_until_variance():
    unknown=stats.power_sample_size(pilot_sd=None,target_effect=[.1,.2])
    assert unknown.confirm_n == 32 and unknown.blind_n == 32
    assert unknown.estimated_family_power is None
    p=stats.power_sample_size(pilot_sd=[.2,.3],target_effect=[.1,.2],
                              simulations=1000,max_n=128,seed=8)
    assert p.confirm_n >= 32 and p.blind_n >= 32
    v=np.column_stack([np.linspace(-1,1,16),np.linspace(-2,2,16)])
    pv=stats.power_sample_size(pilot_sd=None,pilot_vectors=v,target_effect=[.4,.8],
                               simulations=1000,max_n=128,seed=8)
    assert pv.numeric_power_status == 'SIMULATED_FROM_FROZEN_PAIRED_VECTORS'

def test_equivalence_containment_and_exact_binomial_power():
    assert 0 <= stats.equivalence_power(n=32,sd=.2,margin=.2,true_effect=0,
                                         family_size=3,simulations=2000) <= 1
    assert stats.equivalence_power(n=32,sd=.2,margin=.2,true_effect=.5,
                                   simulations=2000) < .01
    weak=stats.exact_binomial_success_power(n=32,success_probability=.8,target_lower_bound=.8)
    strong=stats.exact_binomial_success_power(n=32,success_probability=.99,target_lower_bound=.8)
    assert 0 <= weak < strong <= 1
    with pytest.raises(ValueError): stats.exact_binomial_success_power(n=31,success_probability=.9,target_lower_bound=.8)

def test_combined_family_plan_sizes_rejection_equivalence_and_g1():
    plan=stats.combined_family_power_plan(pilot_sd=[.2],target_effect=[1.0],
        equivalence_sd=.05,equivalence_margin=.4,equivalence_effect=0,
        success_probability=.99,success_lower_bound=.8,target_power=.80,
        max_n=128,simulations=1200,seed=3)
    assert plan.confirm_n>=32 and plan.blind_n>=32
    assert min(plan.rejection_power,plan.equivalence_power,plan.binomial_power)>=.80
