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
    rowpath=tmp_path/'g3-base.json'; snap=rowpath.with_suffix('.npz')
    edges=cycle(8)
    np.savez_compressed(snap,edges=edges,n=8)
    rowpath.write_text(json.dumps({'status':'COMPUTED','graph_sha256':'0'*64}))
    monkeypatch.setattr(scaling.runner,'cheap_path',lambda task,g,tag:rowpath)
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
    # K2 has normalized-L eigenvalues 0 and 2; localized source is exact.
    edges=np.array([[0,1]])
    result=scaling.propagation(2,edges,times=(.25,.5),kappas=(1.,),dts=(.125,.0625))
    assert np.allclose(result['uniform']['heat'][0],[.5+.5*np.exp(-.5),.5-.5*np.exp(-.5)],atol=1e-12)
    # Separate stationary control remains exactly invariant on K2.
    assert np.allclose(scaling.expm_multiply(-.25*scaling._laplacian(2,edges),np.array([.5,.5])),[.5,.5],atol=1e-12)
    for row in result.values():
        for _,dt,acc in row['waves']:
            assert len(acc)==2
            assert all(np.isfinite(energy) for _,_,_,energy,_ in acc)
            assert dt in (.125,.0625)


def test_localized_heat_wave_against_exact_eigen_solution_and_arrival_censoring():
    edges=cycle(6); L=scaling._laplacian(6,edges); x0=np.eye(6)[0]
    heat=scaling.expm_multiply(-.5*L,x0)
    vals,vecs=np.linalg.eigh(L.toarray())
    assert np.allclose(heat,vecs@(np.exp(-.5*vals)*(vecs.T@x0)),atol=1e-12)
    result=scaling.propagation(6,edges,times=(.5,),kappas=(1.,),dts=(.0005,))
    field=result['uniform']['waves'][0][2][0][1]
    exact=np.cos(.5*np.sqrt(vals))
    assert np.allclose(field,vecs@(exact*(vecs.T@x0)),atol=2e-6)
    curve=scaling._arrival_curve([.25,.5],np.array([[1.,0.],[.5,.01]]),[.1,.001])
    assert curve[0]['detected']==1 and curve[0]['censored']==1
    assert curve[1]['arrival_quantiles']['0.5']==pytest.approx(.375)


def test_large_cycle_probe_primitives_stay_sparse_and_sampled():
    n=20000; edges=cycle(n); adj=scaling._adjacency(n,edges)
    sources=np.array([0,5000,10000,15000])
    counts=scaling._ball_counts(adj,sources,np.array([8,16,32]))
    assert np.array_equal(counts,[17,33,65])
    sources_vec,rank=scaling._source_vectors(n,edges)
    assert all(np.count_nonzero(v)==1 for v in sources_vec.values())
    assert not any(isinstance(v,np.ndarray) and v.shape==(n,n) for v in sources_vec.values())


def test_v1_metadata_hash_and_edge_alignment_validation(tmp_path,monkeypatch):
    import json
    from types import SimpleNamespace
    task=SimpleNamespace(key='synthetic',family=50,history=1,root=0,q=50,a=25,b=25)
    edges=cycle(8); folder=tmp_path; monkeypatch.setattr(scaling.runner,'task_folder',lambda task:folder)
    payload=folder/'g3-base.meta-v1.npz'; arrays=dict(edges=edges,tags=np.zeros(8,dtype=np.uint8),edge_birth=np.zeros(8,dtype=np.int64),vertex_birth=np.zeros(8,dtype=np.int64),vertex_tags=np.zeros(8,dtype=np.uint8),events=np.zeros(1,dtype=np.uint8))
    np.savez_compressed(payload,**arrays)
    meta=dict(schema='mgrel05.graph-snapshot',schema_version=1,task_id=task.key,generation=3,n=8,M=8,
        graph_sha256=scaling.m.mg4.run.hash_edges(edges),metadata_status='COMPLETE',metadata_payload_sha256=scaling.m.mg4.run.hash_file(payload),
        **{f'{k}_sha256':scaling.runner.array_hash(v) for k,v in arrays.items()})
    (folder/'g3-base.meta-v1.json').write_text(json.dumps(meta))
    assert scaling._snapshot_metadata(task,3,'base',8,edges)['status']=='VERIFIED'
    arrays['tags'][0]=1
    np.savez_compressed(payload,**arrays)
    with pytest.raises(ValueError,match='payload hash'):
        scaling._snapshot_metadata(task,3,'base',8,edges)


def test_native_base_and_ten_runner_snapshot_contract(tmp_path,monkeypatch):
    import json
    from types import SimpleNamespace
    task=SimpleNamespace(key='synthetic',family=50,history=1,root=0,q=50,a=25,b=25)
    base=cycle(8); ten=base.copy(); ten[0]=[0,2]
    paths={tag:tmp_path/f'g3-{tag}.json' for tag in ('base','10')}
    for tag,edges in (('base',base),('10',ten)):
        np.savez_compressed(paths[tag].with_suffix('.npz'),edges=edges,n=8)
        paths[tag].write_text(json.dumps(dict(status='COMPUTED',graph_sha256=scaling.m.mg4.run.hash_edges(edges))))
    monkeypatch.setattr(scaling.runner,'cheap_path',lambda task,g,tag:paths[tag])
    assert np.array_equal(scaling._graph(task,3,'base')[1],base)
    assert np.array_equal(scaling._graph(task,3,'10')[1],ten)
    monkeypatch.setattr(scaling.runner,'task_folder',lambda task:tmp_path)
    blocked=dict(schema='mgrel05.graph-snapshot',schema_version=1,task_id=task.key,generation=3,n=8,M=8,
        graph_sha256=scaling.m.mg4.run.hash_edges(ten),metadata_status='BLOCKED_TRANSFER')
    (tmp_path/'g3-10.meta-v1.json').write_text(json.dumps(blocked))
    assert scaling._snapshot_metadata(task,3,'10',8,ten)['status']=='BLOCKED_TRANSFER'


def test_edge_tag_correlation_ancestry_and_generation_transfer_controls():
    edges=cycle(10); tags=np.array([0,0,1,1,0,0,1,1,0,0],dtype=np.uint8)
    corr=scaling._tag_geometry_correlation(10,edges,tags,seed=8,sources=10,max_radius=4)
    assert corr['status']=='COMPUTED' and corr['length_status'] in ('FIRST_NONPOSITIVE','E_FOLD','CENSORED')
    assert scaling._tag_geometry_correlation(10,edges,np.zeros(10),seed=1)['status']=='ZERO_VARIANCE'
    ancestry_edges=np.vstack([edges,[0,5]])
    arrays=dict(events=np.array([1,0],dtype=np.uint8),event_edges=np.array([0,5]),event_ages=np.array([1,1]),event_parent_tags=np.array([0,1]),
                vertex_birth=np.array([0,0,1,1,1,1,2,2,2,2]))
    parents=scaling._event_parent_tree(arrays,11)
    assert parents.tolist()==[0,0,1]
    assert scaling._genealogy_distance(1,2,parents)==1
    ancestry=scaling._ancestry_summary(10,ancestry_edges,arrays,seed=1,pairs=32)
    assert ancestry['status']=='COMPUTED' and ancestry['birth_gadget']['groups']==3
    transfer=scaling._growing_transfer_contract(dict(event_index=2,n=10,M=11))
    assert transfer['status']=='EVENT_REPLAY_AVAILABLE_COST_GATED' and transfer['checkpoints'][0]['event_index']==2


def test_full_synthetic_scaling_job_with_verified_metadata(tmp_path,monkeypatch):
    import json
    task=scaling.m.Task(family=50,history=208,root=0)
    folder=tmp_path/task.key; folder.mkdir()
    edges=cycle(8); row=folder/'g3-base.json'; snap=row.with_suffix('.npz')
    np.savez_compressed(snap,edges=edges,n=8)
    row.write_text(json.dumps(dict(status='COMPUTED',graph_sha256=scaling.m.mg4.run.hash_edges(edges))))
    arrays=dict(edges=edges,tags=np.array([0,0,1,1,0,0,1,1],dtype=np.uint8),edge_birth=np.zeros(8,dtype=np.int64),
        vertex_birth=np.zeros(8,dtype=np.int64),vertex_tags=np.zeros(8,dtype=np.int8),events=np.zeros(0,dtype=np.uint8),
        event_edges=np.zeros(0,dtype=np.int64),event_parent_edges=np.zeros((0,2),dtype=np.int64),event_ages=np.zeros(0,dtype=np.int64),event_parent_tags=np.zeros(0,dtype=np.int8))
    meta_npz=folder/'g3-base.meta-v1.npz'; np.savez_compressed(meta_npz,**arrays)
    meta=dict(schema='mgrel05.graph-snapshot',schema_version=1,task_id=task.key,generation=3,n=8,M=8,event_index=0,
        graph_sha256=scaling.m.mg4.run.hash_edges(edges),metadata_status='COMPLETE',metadata_payload_sha256=scaling.m.mg4.run.hash_file(meta_npz),
        **{f'{k}_sha256':scaling.runner.array_hash(v) for k,v in arrays.items()})
    (folder/'g3-base.meta-v1.json').write_text(json.dumps(meta))
    monkeypatch.setattr(scaling.runner,'task_folder',lambda task:folder)
    result=scaling.job(task,3,'base')
    saved=json.loads(Path(result['result']).read_text())
    assert saved['metadata_status']=='VERIFIED'
    assert saved['ancestry']['genealogy']['mean_distance']==0
    assert saved['E6']['tag_correlation_length']['status']=='COMPUTED'
    assert '_field' not in json.dumps(saved)


def test_generation_transfer_and_exact_event_replay_small_sequence():
    task=scaling.m.Task(family=50,history=208,root=0)
    graph=scaling.m.TrackedGraph(task.root,scaling._grammar_for_task(task),task.initial_graph)
    edges=[np.asarray(graph.edges,dtype=np.int64).copy()]; endpoints=[]; parent_tags=[]; events=[]
    for birth in (0,1):
        edge=tuple(graph.edges[0]);endpoints.append(edge);parent_tags.append(graph.tags[edge]);events.append(birth)
        graph.replace(0,birth);edges.append(np.asarray(graph.edges,dtype=np.int64).copy())
    arrays=dict(events=np.asarray(events,dtype=np.uint8),event_parent_edges=np.asarray(endpoints,dtype=np.int64),event_parent_tags=np.asarray(parent_tags,dtype=np.int8))
    replay=scaling.replay_event_snapshots(task,arrays)
    assert [r['event_index'] for r in replay]==[1,2]
    assert np.array_equal(replay[-1]['edges'],edges[-1])
    result=scaling.growing_generation_probe([(2,edges[0])]+[(r['n'],r['edges']) for r in replay],event_indices=[0,1,2],dt=.125)
    assert result['status']=='COMPUTED' and result['rows'][1]['event_index']==1
    assert 'wave_energy_jump' in result['rows'][1] and np.isfinite(result['rows'][1]['wave_energy_jump'])
    assert result['rows'][2]['heat_mass_after_evolve']>0
    assert abs(result['rows'][1]['heat_fixed_operator_mass_residual'])<1e-10


@pytest.mark.parametrize('schedule',['uniform_edge','synchronous_generation'])
def test_runner_event_replay_matches_full_synthetic_g3(schedule):
    task=scaling.m.Task(family=50,history=208,root=0,schedule=schedule)
    row=next(scaling.runner.growth(task,targets=(174,),grammar=scaling.m.TD,detailed=False))
    n,edges,_,_,local=row; arrays=local['_snapshot_arrays']
    replay=scaling.replay_event_snapshots(task,arrays,checkpoints=[])
    assert replay[-1]['n']==n
    assert n==174 and len(edges)==216


def test_synthetic_g3_g4_generation_transfer_pipeline():
    task=scaling.m.Task(family=50,history=208,root=1,schedule='uniform_edge')
    rows=list(scaling.runner.growth(task,targets=(174,1038),grammar=scaling.m.TD,detailed=False))
    assert len(rows)==2
    snapshots=[]; event_ids=[]
    for n,edges,_,_,local in rows:
        arrays=local['_snapshot_arrays']; replay=scaling.replay_event_snapshots(task,arrays,checkpoints=[])
        assert replay[0]['n']==n
        snapshots.append((n,np.asarray(edges,dtype=np.int64))); event_ids.append(len(arrays['events']))
    probe=scaling.growing_generation_probe(snapshots,event_indices=event_ids,dt=.125)
    assert probe['status']=='COMPUTED' and len(probe['rows'])==2
    assert probe['rows'][1]['n']==1038 and probe['rows'][1]['event_index']>probe['rows'][0]['event_index']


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
