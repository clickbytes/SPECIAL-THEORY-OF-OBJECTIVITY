import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scaling


def cycle(n): return np.array([(i,(i+1)%n) for i in range(n)],dtype=int)

def torus(side):
    edges=set()
    ix=lambda x,y:(x%side)*side+(y%side)
    for x in range(side):
        for y in range(side):
            u=ix(x,y)
            edges.add(tuple(sorted((u,ix(x+1,y)))))
            edges.add(tuple(sorted((u,ix(x,y+1)))))
    return np.array(sorted(edges),dtype=int)


def test_exact_ball_counts_cycle_and_torus():
    a=scaling._adjacency(32,cycle(32))
    assert np.array_equal(scaling._ball_counts(a,np.arange(32),np.array([1,2,4,8])),[3,5,9,17])
    a=scaling._adjacency(64,torus(8))
    # Manhattan graph balls on square lattice, before periodic wrap.
    assert np.array_equal(scaling._ball_counts(a,np.arange(64),np.array([1,2,3,4])),[5,13,25,39])


def test_branching_tree_exponential_ball_control():
    edges=[]
    for i in range(31):
        edges.extend([(i,2*i+1),(i,2*i+2)])
    a=scaling._adjacency(63,np.asarray(edges))
    v=scaling._ball_counts(a,np.array([0]),np.array([1,2,3,4]))
    assert np.array_equal(v,[3,7,15,31])
    fit=scaling._slope(np.array([1,2,3,4,5,6]),np.array([3,7,15,31,63,127]),np.ones(6,bool))
    assert fit['status']=='NOT_IDENTIFIABLE'


def test_invalid_graph_is_rejected():
    with pytest.raises(ValueError,match='isolated'):
        scaling._adjacency(3,np.array([[0,1]]))


def test_prespecified_windows_and_failure_retained():
    fit=scaling._slope(np.array([8,16,32]),np.array([2.,4.,8.]),np.ones(3,bool))
    assert fit['status']=='UNRESOLVED'
    assert fit['points']==3
    assert fit['window']==[8.,16.,32.]


def test_corrupt_snapshot_hash_is_rejected(tmp_path,monkeypatch):
    import json
    from types import SimpleNamespace
    task=SimpleNamespace()
    rowpath=tmp_path/'g3-growth.json'; snap=rowpath.with_suffix('.npz')
    edges=cycle(8)
    np.savez_compressed(snap,edges=edges,n=8)
    rowpath.write_text(json.dumps({'graph_sha256':'0'*64}))
    monkeypatch.setattr(scaling.runner,'growth_row_path',lambda task,g:rowpath)
    with pytest.raises(ValueError,match='hash mismatch'):
        scaling._graph(task,3,'base')


def test_two_prespecified_contractions_are_sparse_and_deterministic():
    edges=cycle(8)
    a=scaling._maximal_matching_map(8,edges)
    b=scaling._maximal_matching_map(8,edges)
    assert np.array_equal(a,b)
    assert len(set(a))==4
    n,e=scaling._contract(8,edges,a)
    assert n==4 and e.shape[1]==2 and len(e)==4
    ancestry=scaling._ancestral_gadget_map(10,np.array([[0,1]]))
    assert np.array_equal(ancestry,[0,0,1,1,1,1,2,2,2,2])


def test_sparse_heat_and_wave_exact_small_control():
    # K2 has normalized-L eigenvalues 0 and 2; uniform source is stationary.
    edges=np.array([[0,1]])
    result=scaling.propagation(2,edges,times=(.25,.5),kappas=(1.,),dts=(.125,.0625))
    assert np.allclose(result['uniform']['heat'][0],[.5,.5],atol=1e-12)
    for row in result.values():
        for _,dt,acc in row['waves']:
            assert len(acc)==2
            assert all(np.isfinite(energy) for _,_,_,energy,_ in acc)
            assert dt in (.125,.0625)


def test_radius_threshold_tail_quantiles_and_conservation_residuals():
    edges=cycle(8); adj=scaling._adjacency(8,edges)
    field=np.array([1.,.5,.25,.125,.06,.03,.01,.001])
    row=scaling._radius_summary(adj,0,field)
    assert set(row['quantile_radius'])=={'0.5','0.9','0.99'}
    assert row['threshold_radius']['0.001'] is not None
    assert 0<=row['tail_fraction']['0.001']<=1
    result=scaling.propagation(8,edges,times=(.25,.5),kappas=(1.,),dts=(.125,.0625))
    for data in result.values():
        mass=np.array([np.sqrt(2.)]*8)@data['heat'][0]
        assert np.isclose(mass,np.sqrt(2.),atol=1e-10)
        lap=scaling._laplacian(8,edges)
        for kappa,_,acc in data['waves']:
            assert all(np.isfinite(e) and np.isfinite(e0) for _,_,_,e,e0 in acc)
            for _,field,velocity,energy,_ in acc:
                local=scaling._energy_density(scaling._adjacency(8,edges),field,velocity,kappa)
                assert np.isclose(local.sum(),velocity@velocity+kappa*(field@(lap@field)),atol=1e-10)
                assert set(scaling._energy_radius_summary(scaling._adjacency(8,edges),0,local))=={'0.5','0.9','0.99'}


def test_e6_sparse_relaxation_and_transport_fit_status():
    fit=scaling._relaxation(8,cycle(8))
    assert fit['status']=='COMPUTED'
    assert np.isclose(fit['gap'],1-np.cos(np.pi/4),atol=1e-7)
    assert np.isclose(fit['relaxation_time'],1/fit['gap'])
    unresolved=scaling._transport_change(np.arange(1,7),np.arange(1,7))
    assert unresolved['status']=='UNRESOLVED'
    times=np.arange(1,13,dtype=float); y=np.r_[times[:6]**-1,times[6:]**-3]
    resolved=scaling._transport_change(times,y)
    assert resolved['status'] in ('CHANGEPOINT','NO_RESOLVED_CHANGEPOINT')
    assert 'criterion_improvement' in resolved


def test_random_walk_msd_is_endpoint_distance_squared_against_exact_small_cycle():
    n=8; edges=cycle(n); adj=scaling._adjacency(n,edges)
    transition=np.zeros((n,n),dtype=float)
    for u,neighbors in enumerate(adj):
        transition[u,neighbors]=1/len(neighbors)
    distances=np.zeros((n,n),dtype=float)
    for source in range(n):distances[source]=scaling._distances(adj,source)
    times=np.array([1,2,4,8],dtype=int)
    got_ret,got_msd,ret_se,msd_se=scaling._walk(adj,np.arange(n),np.random.default_rng(20261220),walks=2048,times=times)
    expected_ret=[];expected_msd=[];power=np.eye(n)
    for t in range(1,int(times[-1])+1):
        power=power@transition
        if t in set(times.tolist()):
            expected_ret.append(float(np.trace(power)/n))
            expected_msd.append(float(np.mean(np.sum(power*distances**2,axis=1))))
    assert np.all(np.abs(got_ret-expected_ret)<=5*ret_se+1e-12)
    assert np.all(np.abs(got_msd-expected_msd)<=5*msd_se+1e-12)
    # The unnormalized endpoint MSD on a cycle is distinct from reachable-ball volume.
    assert got_msd[0]==pytest.approx(1.0)
    assert got_msd[-1] < n**2
