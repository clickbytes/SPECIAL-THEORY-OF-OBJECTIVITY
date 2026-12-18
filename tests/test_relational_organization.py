"""Frozen relational-organization regression controls."""
import json, math, sys
from pathlib import Path
import numpy as np
import pytest

HERE=Path(__file__).resolve().parents[1]/"docs"/"material-time"
if not HERE.exists():HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from relational_organization import Graph, torus, random_edges
from relational_local_rewrite import counterexample, LocalGraph
from relational_degree import SlideGraph
from relational_events import apply,linear_extension

def read(n):
    return json.loads((HERE/(n+"-results.json")).read_text())

def test_analytic_local_control_scores():
    x=read("relational-organization")
    for r in x["control"]:
        if r["model"]=="hypercube":
            assert r["q"]==1 and r["diameter"]==r["d"]
        elif r["model"]=="torus":
            d=len(r["lens"])
            assert r["q"]==pytest.approx((2*d-2)/(2*d-1))
        else:
            assert r["q"]==-1 and r["p"]==pytest.approx((r["d"]-1)/2)

def test_global_graph_runs_frozen_gates():
    x=read("relational-organization")
    assert len(x["cells"])==27 and len(x["gates"])==12
    assert not any(r["overall"] for r in x["gates"])
    assert sum(sum(r["passes"]) for r in x["gates"])==0
    for r in x["cells"]:
        assert len(r["models"])==4
        for m in r["models"]:
            assert len(m["stages"])==5
            assert all(0<=v["accept"]<=1 for v in m["stages"])
            assert m["final"]["k"]==r["k"]
            if m["model"]!="relaxed_Q":assert m["final"]["degree_cv"]==0

def test_independent_incremental_update_and_label_invariance():
    g=Graph(32,random_edges(32,4,np.random.default_rng(16)))
    rng=np.random.default_rng(17)
    for _ in range(100):g.propose(rng,False,"Q",1)
    g.verify()
    p=np.random.default_rng(18).permutation(g.n)
    h=Graph(g.n,[(int(p[a]),int(p[b])) for a,b in g.edges])
    assert (g.W,g.S,g.P,g.T)==(h.W,h.S,h.P,h.T)
    z,y=g.metrics(),h.metrics()
    assert z["spectral_dimension"]==pytest.approx(y["spectral_dimension"],abs=1e-10)
    assert z["mean_distance"]==y["mean_distance"]

def test_event_reordering_and_inverse():
    x=read("relational-events")
    assert len(x["cases"])==24
    for r in x["cases"]:
        assert all(r["linear_extension_equal"]) and r["reverse_cnot_identity"] and r["reverse_swap_identity"]
        assert len(r["records"])==5
        for p in r["records"]:
            assert p["mean_swap"]==1
            assert p["mean_cnot"]<=p["mean_potential"]
            assert max(p["source_max_dist"])==p["max_graph_dist"]<=p["max_depth"]
    e=[(0,1),(2,3),(1,2)]
    assert apply(e,[0,1,2],4)==apply(e,[1,0,2],4)

def test_multiscale_plateau_does_not_select_four():
    x=read("relational-multiscale")["rows"]
    assert len(x)==24
    for b in [12,16,20]:
        rows=[r for r in x if r["b"]==b]
        assert max(rows,key=lambda r:r["plateau"]["octaves"])["model"]=="extended1"
        assert not next(r for r in rows if r["model"]=="hypercube")["plateau"]["pass_2octaves"]
    r=next(r for r in x if r["b"]==20 and r["model"]=="extended4")
    assert r["plateau"]["pass_2octaves"] and r["plateau"]["median_ds"]==pytest.approx(4,rel=.03)
    # Independent first-moment small-t check for normalized graph Laplacian.
    lam=np.linalg.eigvalsh(np.diag([4]*64)-np.array([[int(j in a) for j in range(64)] for a in torus([8,8])[0].adj]))/4
    t=1e-5;w=np.exp(-t*lam)
    assert (lam@w)/w.sum()==pytest.approx(1,rel=1e-5)

def test_local_switch_and_nonlocal_veto_counterexample():
    x=read("relational-local-rewrite")
    assert x["counterexample"]==counterexample()
    assert x["counterexample"]["individual"]==[True,True]
    assert not x["counterexample"]["combined_connected"]
    assert len(x["cells"])==18 and not any(g["overall"] for g in x["gates"])
    assert sum(sum(g["passes"]) for g in x["gates"])==0
    g=LocalGraph(32,random_edges(32,4,np.random.default_rng(19)))
    rng=np.random.default_rng(17)
    for _ in range(100):g.local(rng,1)
    g.verify();assert all(len(a)==4 for a in g.adj)

def test_exact_regular_graph_ensemble():
    x=read("relational-exact")
    assert x["complement_equal"]
    a,b=x["data"]
    assert a["total"]==b["total"]==19355
    assert [a["connected"],b["connected"]]==[19320,19355]
    assert a["maxima"][0]["score"]==1 and a["maxima"][0]["count"]==840
    assert b["maxima"][1]["score"]==1.5 and b["maxima"][1]["count"]==35
    for r in x["data"]:
        assert sum(z["count"] for z in r["hist"])==r["connected"]
        assert all(0<=z["prob_max"]<=1+1e-12 for z in r["thermo"])

def test_local_slide_no_fixed_individual_degree():
    x=read("relational-degree")
    assert len(x["cells"])==18 and not any(g["overall"] for g in x["gates"])
    assert sum(sum(g["passes"]) for g in x["gates"])==0
    for r in x["cells"]:
        for m in r["models"]:assert m["final"]["k"]==r["k"]
    g=SlideGraph(32,random_edges(32,4,np.random.default_rng(19)),4)
    rng=np.random.default_rng(17)
    for _ in range(150):g.slide(rng,1)
    g.verify();assert len(g.edges)==64 and len({len(a) for a in g.adj})>1

def test_detailed_balance_exact_ensembles():
    x=read("relational-mh")
    assert [r["states"] for r in x["rows"]]==[3660,4945,455]
    for r in x["rows"]:
        assert r["components"]==1 and r["ratio_error"]<1e-12 and r["qrow_error"]<1e-12
        for s in r["steps"]:
            assert s["min_diag"]>-1e-12
            assert max(s["row_error"],s["balance_error"],s["stationarity_error"])<1e-12
