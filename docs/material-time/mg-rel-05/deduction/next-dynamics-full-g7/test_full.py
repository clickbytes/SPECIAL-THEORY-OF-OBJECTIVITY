"""Bounded stream compatibility and independent gap method controls."""
from pathlib import Path
import numpy as np
import pytest

from fixture import CASES,task_for,words
from stream_probe import stream_propagate,scaling
from compare import difference
from verified_relaxation import verified_gap
from corrected import uniform_vertex


def legacy_view(n,edges):
    raw=scaling.propagation(n,edges)
    adj=scaling._adjacency(n,edges)
    degree=np.array([len(row) for row in adj],float)
    output={}
    for key,source in raw.items():
        s=int(source["source"].argmax())
        heat=[]
        for t,x in zip((.25,.5,1.,2.),source["heat"]):
            heat.append(dict(time=t,ordinary_sum=float(x.sum()),
                             degree_weighted_mass=float(np.sqrt(degree)@x),radius=scaling._radius_summary(adj,s,x),
                             l2=float(np.linalg.norm(x))))
        waves=[];fields={}
        for k,dt,acc in source["waves"]:
            rows=[]
            for t,x,v,e,e0 in acc:
                local=scaling._energy_density(adj,x,v,k)
                amplitude=scaling._radius_summary(adj,s,x)
                rows.append(dict(time=t,energy=e,energy0=e0,
                    relative_energy_residual=abs(e-e0)/max(abs(e0),1e-14),
                    energy_quantile_radius=scaling._energy_radius_summary(adj,s,local),
                    amplitude_threshold_radius=amplitude["threshold_radius"],amplitude_tail_fraction=amplitude["tail_fraction"],
                    field_l2=float(np.linalg.norm(x)),velocity_l2=float(np.linalg.norm(v))))
            fields[(k,dt)]=[x for _,x,*_ in acc]
            waves.append(dict(kappa=k,dt=dt,rows=rows))
        dt_halving=[]
        for k in scaling.KAPPAS:
            for t,a,b in zip((.25,.5,1.,2.),fields[(k,.125)],fields[(k,.0625)]):
                dt_halving.append(dict(kappa=k,time=t,dt_coarse=.125,dt_fine=.0625,
                    relative_l2_difference=float(np.linalg.norm(a-b)/max(np.linalg.norm(b),1e-14))))
        output[key]=dict(source_vertex=s,source_weight=1.0,heat=heat,
                         heat_arrival=scaling._arrival_curve((.25,.5,1.,2.),source["heat"],scaling.THRESHOLDS),
                         wave=waves,dt_halving=dt_halving,source_rank_mean_distance=float(np.mean(source["rank"])))
    return output


@pytest.mark.parametrize("edges",[
    [(i,i+1) for i in range(16)],
    [(0,i) for i in range(1,32)],
    [(0,1),(1,2),(2,0),(2,3),(3,4)],
])
def test_native_legacy_stream_view(edges):
    edges=np.asarray(edges)
    n=int(edges.max())+1
    old=legacy_view(n,edges)
    new,corrected=stream_propagate(n,edges,[7,8],legacy_sources=True)
    result=difference(old,new)
    assert not result["mismatches"]
    assert result["max_abs"]<=1e-10
    assert all(len(s["heat"])==5 and len(s["dt_halving"])==12 for s in corrected["sources"].values())


def test_seeded_uniform_and_mass():
    n=17;edges=np.asarray([(i,i+1) for i in range(n-1)])
    _,corrected=stream_propagate(n,edges,[42])
    assert corrected["sources"]["uniform"]["source_vertex"]==uniform_vertex(n,[42])
    assert corrected["times"][0]==0.
    assert max(r["mass_check"]["relative_mass_error"] for s in corrected["sources"].values() for r in s["heat"])<=1e-10


def test_independent_gap_on_path():
    n=17;edges=np.asarray([(i,i+1) for i in range(n-1)])
    result=verified_gap(n,edges)
    assert result["status"]=="NUMERIC_INDEX_BRACKET"
    assert result["gap"]==pytest.approx(1-np.cos(np.pi/(n-1)),rel=1e-7)


def test_fixture_keys_and_streams():
    assert len({task_for(i).key for i in range(6)})==6
    for i,(schedule,initial) in enumerate(CASES):
        t=task_for(i)
        assert t.key.startswith("D01-R3-EXPLORATORY-") and t.grammar=="B"
        assert t.schedule==schedule and t.initial_graph==initial
    assert len({tuple(words(i,j)) for i in range(6) for j in range(4)})==24
