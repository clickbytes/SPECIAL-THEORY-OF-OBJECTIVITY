"""R4 numeric admission, fallback, isolation and atomic recovery controls."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import uuid

import pytest
import fast_executor as r4
import executor as r3
from coverage_mapping import uniform_vertex
from test_coverage import fake_inputs

HERE=Path(__file__).resolve().parent


def fixtures():
    candidate=json.load(open(HERE/'evidence/fast-triangle/case4-fast-variant.json'))['candidate']
    fallback=json.load(open(HERE/'evidence/triangle-guarded/case4-base-cached.receipt.json'))['relaxation']
    return candidate,fallback


def test_numeric_gate_and_fallback():
    fast,n02=fixtures()
    assert r4.fast_gate(fast) and r4.n02_gate(n02)
    selected=r4.fast_first(671847,[],candidate_solver=lambda n,e:fast,fallback_solver=lambda n,e:pytest.fail('fallback called'))
    assert selected['fast_first']['selected']=='fast' and r4.selected_gate(selected,671847)
    for key in ('residual','null_residual','null','count','threshold','congruence','nonfinite','shift'):
        bad=deepcopy(fast)
        if key=='residual':bad['runs'][0]['residuals'][1]=1.
        elif key=='null_residual':bad['runs'][0]['residuals'][0]=2e-12
        elif key=='null':bad['runs'][0]['null_alignment_error']=.1
        elif key=='count':bad['brackets'][-1]['lower_counts'][1]['count']=2
        elif key=='threshold':bad['brackets'][-1]['lower']*=.9
        elif key=='congruence':bad['brackets'][-1]['upper_counts'][0]['congruent']=False
        elif key=='nonfinite':bad['runs'][0]['values'][1]=float('nan')
        else:bad['runs'][0]['shift']=-1.
        assert not r4.fast_gate(bad)
        result=r4.fast_first(671847,[],candidate_solver=lambda n,e:bad,fallback_solver=lambda n,e:n02)
        assert result['fast_first']['selected']=='N02_fallback' and r4.selected_gate(result,671847)
        r3.canonical(result)
    def failure(n,e):raise MemoryError('test cap')
    held=r4.fast_first(671847,[],candidate_solver=failure,fallback_solver=failure)
    assert held['status']=='WITHHELD_INDEX' and r4.selected_gate(held,671847)


def test_small_retains_n02_dense_and_schema_isolation(tmp_path):
    raw=next((HERE/'executor-evidence/native-g3/results').glob('*.gz'))
    n02=json.loads(gzip.decompress(raw.read_bytes()))['native_compatibility_view']['E6']['relaxation']
    small=r4.fast_first(174,[],candidate_solver=lambda n,e:pytest.fail('small fast called'),fallback_solver=lambda n,e:n02)
    assert small['fast_first']['selected']=='N02_small' and r4.selected_gate(small,174)
    old_hash=r3.digest(r3.code_manifest())
    prior=HERE/'executor-evidence/native-g3'
    probe='probe:f50-h201-r0-q05000-a02500-b02500-B-candidate:g3:base'
    assert probe in r4.prior_ids([prior])
    workspace=tmp_path/'r4'
    with r4.configured():
        result=r3.plan(r3.LAB,workspace,[probe],False,3043235587,None,[prior])
        assert result['coverage_counts']=={'PRIOR_FULL_RELEASE':1} and result['schema']==r4.SCHEMA
        assert r3.read_manifest(workspace)[1]['schema']==r4.SCHEMA
        with pytest.raises(ValueError):r3.read_manifest(prior)
    assert r3.digest(r3.code_manifest())==old_hash
    with pytest.raises(ValueError):r3.read_manifest(workspace)


def test_r4_atomic_recovery(tmp_path):
    proposal=next(p for p in r3.projection()[0] if p['generation']==4 and p['tag']=='base' and p['initial_graph']=='single_edge')
    refs=fake_inputs(proposal);n=refs[-1]['n'];words=[123]
    policy=dict(policy='baseline_paired_seeded_uniform',baseline_graph_sha256='b'*64,baseline_snapshot_sha256='a'*64,
                seed_words=words,source_ids=dict(uniform=uniform_vertex(n,words),central=0,peripheral=1))
    task=r4.final_identity(proposal,refs,policy,'f'*64); old=r3.final_identity(proposal,refs,policy,'f'*64)
    assert task['id'].startswith(r4.PREFIX) and task['id']!=old['id']
    def failed(n,e):raise MemoryError('held')
    gap=r4.fast_first(n,[],candidate_solver=failed,fallback_solver=failed)
    record=dict(status='COMPUTED',n=n,m=refs[-1]['m'],seed_words=task['identity']['native_e5_seed_words'],
        source_graph_sha256='b'*64,snapshot_sha256='a'*64,return_probability=[],msd_graph_distance=[],stationary_weighted={},
        fits={},E6={'relaxation':gap},propagation={},growing_dynamics={},corrected_propagation={'status':'HELD_PROPAGATION'})
    for name in ('state','results','attempts','logs'):(tmp_path/name).mkdir()
    manifest='3'*64;attempt=uuid.uuid4().hex
    with r4.configured():
        r3.write_state(tmp_path,task,manifest,'RUNNING',attempt)
        status,checksum=r3.write_result(tmp_path,task,manifest,attempt,record,1,1)
        assert status=='COMPUTED_WITH_HELD' and r3.inspect(tmp_path,task,manifest)['status']=='RECOVERABLE'
        r3.recover(tmp_path,task,manifest)
        assert r3.inspect(tmp_path,task,manifest)==dict(status=status,result_sha256=checksum)
        path=r3.paths(tmp_path,task)[1];path.write_bytes(b'broken')
        assert r3.inspect(tmp_path,task,manifest)['status']=='CORRUPT'
        r3.archive_records(tmp_path,task)
        assert r3.inspect(tmp_path,task,manifest)['status']=='PENDING'
    with pytest.raises(ValueError):r3.paths(tmp_path,task)
