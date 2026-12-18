"""Frozen synthetic gates, exact controls, and saved results."""
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
import pytest

HERE=Path(__file__).resolve().parents[1]/"docs"/"material-time"
if not HERE.exists():
    HERE=Path(__file__).resolve().parent

def read(name):
    return json.loads((HERE/(name+"-results.json")).read_text())

def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

def test_conformal_volume_and_same_scale_counterexample():
    eta=np.diag([-1.,1,1,1])
    for ell in [.1,1.,3.]:
        assert abs(np.linalg.det(ell**2*eta))==pytest.approx(np.linalg.det(ell**2*np.eye(4)))
        assert (ell**2*eta)[0,0]<0
    q=np.array([1.,1,0,0])
    for rapidity in [-2.,-.3,0.,.5,2.]:
        c,s=math.cosh(rapidity),math.sinh(rapidity)
        B=np.eye(4); B[:2,:2]=[[c,-s],[-s,c]]
        assert B.T@eta@B==pytest.approx(eta,abs=1e-12)
        assert np.linalg.det(B)==pytest.approx(1)
        assert q@B.T@eta@B@q==pytest.approx(0,abs=1e-12)

def test_lattice_frozen_gates():
    x=read("fundamental-scale")["lattice"]
    assert len(x)==40
    for gap in [.1,.3,.7,1.]:
        for q in [.01,.1,.25,.5,1.]:
            a,b=[r for r in x if r["gap"]==gap and r["k"]==q]
            assert not a["improved"] and b["improved"]
            assert 0<b["max_abs_mass_residual"]<a["max_abs_mass_residual"]
            if q==.01:
                assert a["max_abs_mass_residual"]<1e-4
    m=load("fundamental_scale")
    for imp,order in [(False,4),(True,6)]:
        k=.1
        e1=abs(m.spatial_symbol([k,0,0],imp)[0]-k*k)
        e2=abs(m.spatial_symbol([k/2,0,0],imp)[0]-(k/2)**2)
        assert e1/e2==pytest.approx(2**order,rel=.003)

def test_coupled_shared_tensor_and_generic_fail():
    x=read("fundamental-scale")["coupled"]
    assert max(x["common_max_abs_residual"])<1e-10
    assert x["generic_max_abs_residual"][-1]>.1
    assert x["generic_high_k_slopes"]==pytest.approx([.64,1,1.44])
    assert min(x["generic_low_k_slope_min"])<.7
    assert max(x["generic_low_k_slope_max"])>1.3

def test_running_and_transmutation():
    x=read("fundamental-scale")
    y=x["running"]
    assert y["required_A_power"]==pytest.approx(14/19)
    for r in y["rows"]:
        assert r["power"]==pytest.approx(.1*10**(-r["A"]*r["decades"]))
        assert r["log_slow"]>r["power"]
    z=x["transmutation"]
    for r in z["rows"]:
        assert r["log10_ratio"]==pytest.approx(-1/(2*z["b"]*r["g"]**2*math.log(10)))
        assert r["log10_shift_plus_1pct"]==pytest.approx(r["log10_ratio"]*(1/1.01**2-1))

def test_ising_independent_spin_diagonalization():
    x=read("critical-scale")
    assert len(x["finite_size"]["rows"])==15
    assert x["finite_size"]["max_abs_diff"]<1e-8
    for r in x["finite_size"]["rows"]:
        assert r["spin_gap"]==pytest.approx(r["fermion_gap"],abs=1e-8)
        if r["h"]==1:
            assert r["spin_gap"]==pytest.approx(r["critical_exact"],abs=1e-8)
    m=load("critical_scale")
    assert m.spin_gap(4,1.2)==pytest.approx(m.fermion_gap(4,1.2),abs=1e-8)
    assert abs(x["finite_size"]["critical_scaling"][-1]["n_gap"]-math.pi)<.004

def test_ising_duality_and_scaling():
    x=read("critical-scale")
    for r in x["spectrum"]:
        assert r["gap_xi_over_hbar_c"]==pytest.approx(2*math.sinh(abs(math.log(r["h"]))/2)/abs(math.log(r["h"])))
        assert max(abs(p["duality_residual"]) for p in r["rows"])<1e-12
    for mu in [0,.2,1.]:
        for p in [.2,1.,2.]:
            z=[abs(r["relative_error"]) for r in x["continuum"] if r["mu"]==mu and r["p"]==p]
            assert z[-1]<z[0]

def test_one_loop_velocity_sign_and_ode():
    m=load("velocity_network")
    assert m.beta(1,1,.3)[:2]==pytest.approx([0,0])
    assert m.beta(1,1,.3)[2]==pytest.approx(5*.3**3/(16*math.pi**2))
    x=read("velocity-network")
    for r in x["flows"]:
        st=r["steps"]
        assert r["max_tolerance_difference"]<1e-8
        lo,hi=sorted([1,r["cb0"]])
        for z in st:
            assert lo-1e-12<=z["cf"]<=hi+1e-12
            assert lo-1e-12<=z["cb"]<=hi+1e-12
        assert st[-1]["g"]<st[0]["g"]
        assert all(st[i]["mismatch"]>=st[i+1]["mismatch"]-1e-14 for i in range(len(st)-1))
        if r["cb0"]!=1:
            assert st[4]["mismatch"]>1e-15
            assert st[4]["mismatch"]>st[4]["fixed_g_mismatch"]

def test_weighted_network_kernel_and_cut():
    x=read("velocity-network")["networks"]
    assert [r["nullity"] for r in x]==[1,3,2,1,1,1,1]
    for r in x:
        assert r["symmetry_residual"]<1e-12
        assert min(r["eigenvalues"])>-1e-12
        assert r["weighted_mean"]==pytest.approx(r["weighted_mean0"],abs=1e-12)
        if r["w"] is not None and r["w"]>0:
            assert r["weakest_positive"]<=r["cut_bound"]+1e-12
    assert x[4]["weakest_positive"]/x[3]["weakest_positive"]==pytest.approx(100,rel=.02)

def test_euclidean_gap_independent_quadrature():
    x=read("euclidean-scale")["gap"]
    assert max(r["grids"][-1]["abs_error"] for r in x["integration"])<1e-6
    m=load("euclidean_scale")
    assert m.heat(3,.3)==pytest.approx(m.direct(3,.3,64),abs=1e-6)
    d2,d3,d4=x["limits"]
    assert d2["rows"][-1]["slope"]==pytest.approx(1/(2*math.pi),rel=2e-5)
    assert d3["rows"][-1]["asymptotic_ratio"]==pytest.approx(1/(4*math.pi),rel=2e-4)
    # Four-dimensional convergence to log asymptotic is slow; retain finite correction.
    assert d4["rows"][-1]["asymptotic_ratio"]>1/(16*math.pi**2)
    assert abs(d4["rows"][-1]["asymptotic_ratio"]-1/(16*math.pi**2)) < abs(d4["rows"][1]["asymptotic_ratio"]-1/(16*math.pi**2))
    assert max(abs(r["residual"]) for r in x["roots"])<1e-9

def test_euclidean_transfer_and_reflection():
    x=read("euclidean-scale")["transfer"]
    assert max(r["max_fourier_error"] for r in x)<1e-10
    assert min(r["min_reflection_eigenvalue"] for r in x)>-1e-12
    for r in x:
        assert r["rest_gap"]*r["xi"]==pytest.approx(1)
        assert r["speed_squared"]==pytest.approx(r["rest_gap"]/math.sinh(r["rest_gap"]))
        if r["q"]>0: assert abs(r["mass_residual"])>1e-12

def test_graph_degree_not_geometry():
    x=read("graph-selection")
    assert all(abs(r["mean_lambda"]-8)<1e-4 for r in x["refined"])
    dims=[r["heat"][-1]["spectral_dimension"] for r in x["refined"]]
    assert dims[:3]==pytest.approx([1,2,4],rel=.01)
    assert dims[3]>100 and dims[-1]<1e-10
    assert all(r["ascending_f"][0]=="disconnected_K9" and r["ascending_f"][1]=="connected_K9_chain" for r in x["ranks"])
    assert max(r["max_free_energy_difference"] for r in x["comparison"])<1e-7

def test_cospectral_nonisomorphic_geometry():
    x=read("cospectral")
    assert all(r["exact_srg"] for r in x["factors"])
    assert [r["cliques4"] for r in x["factors"]]==[8,0]
    for p in x["products"]:
        assert p["both_degree8"] and p["spectrum_max_diff"]<1e-10
        assert p["cliques4"]==[p["n"]*8,0]
        assert max(max(r["gap_diff"],r["f_diff"]) for r in p["rows"])<1e-10
    m=load("cospectral")
    assert [m.cliques4(a) for a in m.factors()]==[8,0]

def test_homogenized_tensor_controls():
    x=read("homogenization")
    assert np.array(x["uniform"][0]["A"])==pytest.approx(np.eye(4),abs=1e-12)
    assert np.array(x["uniform"][1]["A"])==pytest.approx(np.diag([2,1,1,1]),abs=1e-12)
    for r in x["results"]:
        for z in r["iso"]+r["biased"]:
            assert z["min_eig"]>0
            assert min(z["lower_bound_min_eig"],z["upper_bound_min_eig"])>-1e-8
            assert z["max_relative_residual"]<1e-8
            assert np.array(z["A"])==pytest.approx(np.array(z["A"]).T,abs=1e-12)
        assert r["biased_summary"]["mean_axis_ratio"]>1.8
    assert x["results"][-1]["iso_summary"]["mean_individual_anisotropy"]<x["results"][0]["iso_summary"]["mean_individual_anisotropy"]/5

def test_dispersion_screen_conditional_coefficients():
    x=read("dispersion-screen")
    assert len(x["rows"])==6
    for r in x["rows"]:
        coef=r["F"]+(r["mode"]=="euclidean_transfer")
        assert r["upper_a_over_lplanck"]==pytest.approx(math.sqrt(12/coef)/x["quadratic_bound_over_Eplanck"])
        assert abs(r["controls"][0]["relative_error"])<3e-5
        assert abs(r["controls"][1]["relative_error"])<.003

def test_local_constraint_correction():
    x=read("local-saddle")
    for a,b in zip(x["coarse"],x["refined"]):
        assert b["local_residual"]<1e-10
        assert b["minimum_eigenvalue"]>0
        assert b["f_local"]>=b["f_uniform"]-1e-12
        assert b["f_local"]==pytest.approx(a["f_local"],abs=1e-8)
        assert b["uniform_local_residual"]>b["local_residual"]
    g=read("graph-selection")
    ring=next(r for r in g["refined"] if r["model"]=="ring_range4")
    for a,b in zip(x["refined"],ring["rows"]):
        assert a["f_local"]<b["saddle_f"]

def test_local_geometry_and_compactification():
    x=read("local-geometry")
    assert x["bipartite"]["curvature"]==0 and x["bipartite"]["max_completions"]==7
    assert x["tree"]["curvature"]==-1.5 and x["tree"]["square_pairs"]==[28,0,0]
    for r in x["tori"]:
        assert r["curvature"]==0 and r["square_pairs"]==[4,24,0]
        assert [r["ball2_nodes"],r["ball2_edges"]]==[41,64]
        z=next(z for z in r["dimensions"] if z["t"]==100)
        assert z["spectral_dimension"]==pytest.approx(r["extended"],rel=.002)
