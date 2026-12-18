"""Regression tests for exploratory relational-clock diagnostics.
They test exact identities and saved artifact consistency, not a physical theory.
"""
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
import pytest

ROOT=Path(__file__).resolve().parents[1]/"docs"/"material-time"
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8"))

def test_conformal_interval_volume_and_clock():
    for T in (1,.5,.25,.125):
        for x in (0,1):
            a=.4
            V=quad(lambda y: (T-2*abs(y))*math.exp(2*a*(x+y)), -T/2,T/2,points=[0])[0]
            assert V==pytest.approx(math.exp(2*a*x)*(math.cosh(a*T)-1)/a**2,rel=1e-12)
            assert math.sqrt(2*V)/(math.exp(a*x)*T)==pytest.approx(math.sinh(a*T/2)/(a*T/2),rel=1e-12)
            assert math.sqrt(2*V)>math.exp(a*x)*T

def test_density_compensation_exact_in_any_dimension():
    for d in (2,3,4,5):
        for x in np.linspace(-2,2,9):
            omega=math.exp(.4*x)
            assert omega**(-d)*omega**d==pytest.approx(1,rel=1e-14)

def test_clock_phase_and_reparametrization():
    for omega in (.4,1,1.8):
        assert (7*omega)*(2/omega)==pytest.approx(14)
    assert 10*math.sqrt(1-.8**2)==pytest.approx(6)

def test_rank_deficiency_and_calibration():
    A=np.array([[1,.5,1,.5],[1,-.5,1,-.5]])
    nulls=np.array([[1,0,-1,0],[0,1,0,-1]])
    assert np.all(A@nulls.T==0)
    assert np.linalg.matrix_rank(A)==2
    assert np.linalg.matrix_rank(np.vstack([A,[0,0,1,0],[0,0,0,1]]))==4
    assert read("relational-clock-results.json")["design_ranks"]["both_calibrations"]==4

def test_saved_counts_and_bias_not_interpreted_as_universality():
    data=read("relational-clock-results.json")
    assert len(data["flat"])==12 and len(data["paths"])==9
    for x in data["flat"]:
        assert x["reference"]==pytest.approx(math.sqrt(1-x["beta"]**2))
        assert x["count_tau"]==pytest.approx(math.sqrt(2*x["N"]["mean"]/x["rho"]))
    for x in data["conformal"]:
        assert x["expected_ratio"]==pytest.approx(math.exp(.4))
        assert x["geodesic_over_stationary"]==pytest.approx(math.sinh(.4*x["T"]/2)/(.4*x["T"]/2))
    assert {x["pieces"] for x in data["paths"]}=={2,4,8}

def test_controls_artifact():
    data=read("relational-controls-results.json")
    for x in data["dimensions"]:
        d=x["d"]
        assert x["expected"]==pytest.approx(math.gamma(d+1)*math.gamma(d/2)/(2*math.gamma(1.5*d)))
        assert x["nearest"]==d
    assert all(x["order_differences"]==0 for x in data["boosts"])
    assert len({x["lattice_count"] for x in data["boosts"]})>1
    assert data["clock_correlation"]["trace_distance"]==pytest.approx(.5)

@pytest.mark.parametrize("filename",["relational-generative-results.json","relational-generative-refinement-results.json"])
def test_generative_frozen_criteria(filename):
    data=read(filename)
    chosen=min(data["training"],key=lambda x:abs(x["mean"][0]-.5))["p"]
    assert chosen==data["chosen_p"]
    assert [x["n"] for x in data["heldout"]]==[128,256,512,1024]
    for x in data["heldout"]:
        a,b=x["candidate"],x["reference"]
        delta=np.array(a["mean"])-np.array(b["mean"])
        se=np.hypot(a["se"],b["se"])
        assert np.allclose(delta,x["difference"])
        assert np.allclose(se,x["pooled_se"])
        assert (np.abs(delta)<=np.maximum([.02,.02,.1],3*se)).tolist()==x["passes"]
    assert not data["overall_pass"]
    if "refinement" in filename:
        assert data["heldout"][1]["passes"]==[True,False,False]
