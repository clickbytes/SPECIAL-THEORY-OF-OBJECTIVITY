"""Regression controls for predeclared joint graph/matter studies."""
import json, math, sys
from pathlib import Path
import numpy as np
import pytest
HERE=Path(__file__).resolve().parents[1]/"docs"/"material-time"
if not HERE.exists():HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from joint_dynamics import equilibrium, ensemble, spin_data, graph_moves, lift, scaling, locking
from projected_cone import run as cone_run
from matter_topology import analyze, torus, fixtures

def read(name):return json.loads((HERE/(name+"-results.json")).read_text())

def test_exact_joint_equilibrium():
    rows=read("joint-equilibrium")["data"]
    assert sum(x["graphs"] for x in rows)==9060
    assert sum(x["graphs"]*x["spin_states"] for x in rows)==579840
    for a in rows:
        assert len(a["rows"])==15
        assert a["max_even_trace_relerror"]<1e-12
        for r in a["rows"]:
            assert r["spin_flip_error"]<1e-12
            assert r["kl_graph"]>=-1e-12
            if r["K"]==0:
                assert r["factorization_error"]<1e-12
                assert r["M2"]==pytest.approx(1/6)
                assert r["edge_agreement"]==pytest.approx(.5)
    # Independent exhaustive tiny-size replay.
    t=equilibrium(4,4)
    assert t["graphs"]==15 and t["max_even_trace_relerror"]<1e-12

def test_graph_and_joint_positive_lift():
    graphs=read("joint-graph")["data"]
    joint=read("joint-joint")["data"]
    rows=[r for x in graphs for r in x["rows"]]+joint["rows"]
    assert len(rows)==21 and all(r["passed"] for r in rows)
    for r in rows:
        assert r["balance_error"]<1e-12
        assert r["max_exit"]<=1+1e-12
        assert abs(r["eigenvalues"][0])<1e-10
        assert r["gap"]>0
    assert joint["graphs"]*joint["spin_states"]==6560

def test_same_equilibrium_distinct_dynamics():
    j=read("joint-joint")["data"]["rows"]
    for K in [-.5,0,.5]:
        r=[x for x in j if x["K"]==K]
        assert np.ptp([x["mean_F"] for x in r])<1e-12
        assert np.ptp([x["M2"] for x in r])<1e-12
    # At K=0, generator is Kronecker sum: independent spin flip gap 2/n.
    E,I,G,A,v,O=ensemble(5,6)
    src,dst,q,rev=graph_moves(5,6,E,I,G,A)
    d=lift(.25*v[:,0],src,dst,q,rev,v[:,0])["gap"]
    for r in [x for x in j if x["K"]==0]:
        assert r["gap"]==pytest.approx(min(r["r"]*d,(1-r["r"])*2/5),abs=1e-10)

def test_known_dynamical_exponents():
    x=scaling()
    assert abs(x["glauber_z"]-2)<.05
    assert abs(x["tfim_z"]-1)<.01
    assert x["glauber"][-1]["gap"]*x["glauber"][-1]["xi"]**2==pytest.approx(.5,rel=.001)

def test_locking_and_projection():
    for x in locking():
        for r in x["rows"]:
            assert r["matrix_eigen_error"]<1e-12
        if x["M"]:
            assert x["rows"][0]["low_slope"]==pytest.approx(x["mean_speed_squared"],rel=1e-5)
        else:
            assert x["rows"][0]["low_slope"]==pytest.approx(min(x["c1"]**2,x["c2"]**2))
    x=cone_run();assert x["rank"]==2
    for r in x["rows"]:
        assert r["analytic_splitting_error"]<1e-12
        assert r["basis_rotation_error"]<1e-12
        assert r["rows"][0]["max_slope_relerror"]<1e-4
        assert all(v["positive"] for v in r["rows"])
        if r["eps"]==0:
            assert max(v["normalized_splitting"] for v in r["rows"])<1e-12
            assert max(v["analytic_error"] for v in r["rows"])<1e-12

def test_equal_degree_matter_topology():
    rows=read("matter-topology")["rows"]
    assert len(rows)==17
    for r in rows:
        assert sum(r["histogram"])==2**r["n"]
        assert r["rows"][3]["loop"]==pytest.approx(0,abs=1e-12)
        if r["bipartite"]:
            assert r["histogram"]==r["histogram"][::-1]
            assert [v["logZ"] for v in r["rows"]]==pytest.approx([v["logZ"] for v in r["rows"][::-1]],abs=1e-12)
    c=[r for r in rows if r["n"]==16 and r["name"] in ["torus","hypercube"]]
    assert c[0]["histogram"]==c[1]["histogram"]
    x=analyze(12,"torus",torus(12))
    assert x["histogram"]==next(r["histogram"] for r in rows if r["n"]==12 and r["name"]=="torus")
