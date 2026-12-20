import json
from pathlib import Path
import numpy as np
import e2_e3_readout as readout
import campaign
import mechanisms as m
import runner as r


def test_asymmetric_identity_expectation_and_missing_rows(tmp_path,monkeypatch):
    tasks=tmp_path/'tasks.jsonl'
    item={'id':'grow:f50-h201-r0-q05000-a05000-b00000-TD-identity',
          'kind':'growth','experiments':['E2'],'task':{'root':0,'q':50,'a':50,'b':0,
          'kernel':'identity','schedule':'uniform_edge','initial_graph':'single_edge'}}
    tasks.write_text(json.dumps(item)+'\n')
    folder=tmp_path/'data'/item['id'].removeprefix('grow:'); folder.mkdir(parents=True)
    expected=readout.expected_identity(0,.5,.5,0,43,1)
    row={'status':'COMPUTED','n':174,'local':{'active_D_share':1-expected,
      'identity_exact_mean':expected,'cumulative_drift':{'innovation':.1,'copy':0},
      'frozen_graph_interventions':{'candidate':{'delta':.02}},
      'interface':{'age_classes':{'T0-D1':{'count':2,'signed_units':1}}}}}
    (folder/'g3-base.json').write_text(json.dumps(row))
    release=tmp_path/'release.json'; release.write_text(json.dumps({'code_sha256':'test','ledger_files':[{'path':'tasks.jsonl','sha256':readout.sha(tasks)}]}))
    monkeypatch.setattr(campaign,'state',lambda row,revision: {'status':'COMPUTED'})
    result=readout.build_readout(tasks,tmp_path/'data',tmp_path/'state',release)
    assert result['counts']=={'COMPUTED':1,'MISSING':4}
    g3=result['rows'][0]
    assert g3['M']==216 and abs(g3['identity_residual'])<1e-14
    assert g3['cumulative_drift']['innovation']==.1


def test_metadata_age_strata_and_blocked_transfer(tmp_path):
    task_obj=m.Task(50,201,0,initial_graph='path_2',schedule='synchronous_generation')
    task=task_obj.as_dict()
    row_path=tmp_path/'g3-base.json'
    row_path.write_text(json.dumps({'status':'COMPUTED','n':347,'local':{'interface':{},
      'cumulative_drift':{'innovation':None},'frozen_graph_interventions':{}}}))
    edges=np.asarray([(i,i+1) for i in range(432)],dtype='<i8')
    native=row_path.with_suffix('.npz'); np.savez(native,edges=edges,n=np.asarray(347))
    arrays={'edges':edges,'tags':np.zeros(432,dtype='u1'),'edge_birth':np.zeros(432,dtype='<i8'),
      'vertex_birth':np.zeros(347,dtype='<i8'),'vertex_tags':np.full(347,-1,dtype='i1'),
      'events':np.asarray([0,1,0,0],dtype='u1'),'event_edges':np.arange(4,dtype='<i8'),
      'event_ages':np.ones(4,dtype='<i8'),'event_parent_tags':np.array([0,1,1,0],dtype='i1'),
      'event_parent_edges':np.asarray([(0,1),(1,2),(2,3),(3,4)],dtype='<i8')}
    folder=row_path.parent; meta=folder/'g3-base.meta-v1.json'
    native_hash=m.mg4.run.hash_file(native)
    r.write_snapshot_metadata(folder,3,task_obj,dict(n=347,M=432,event_index=4),arrays,
      m.mg4.run.hash_edges(edges),native_snapshot_sha256=native_hash)
    row=readout.row_readout('x',task,3,row_path,meta)
    assert row['n']==347 and row['M']==432
    assert row['event_age_strata']['0']=={'count':4,'parent_tag_sum':2,'child_tag_sum':1,'changed':1}


def test_partial_row_is_in_progress_until_state_is_computed(tmp_path,monkeypatch):
    tasks=tmp_path/'tasks.jsonl'
    item={'id':'grow:partial','kind':'growth','gmax':3,'experiments':['E3'],'task':{'root':0}}
    tasks.write_text(json.dumps(item)+'\n')
    folder=tmp_path/'data'/'partial'; folder.mkdir(parents=True)
    (folder/'g3-base.json').write_text(json.dumps({'status':'COMPUTED','n':174,'local':{'active_D_share':.5}}))
    release=tmp_path/'release.json'; release.write_text(json.dumps({'code_sha256':'test','ledger_files':[{'path':'tasks.jsonl','sha256':readout.sha(tasks)}]}))
    monkeypatch.setattr(campaign,'state',lambda row,revision: {'status':'PENDING'})
    result=readout.build_readout(tasks,tmp_path/'data',tmp_path/'state',release)
    assert result['counts']['IN_PROGRESS']==1
    assert result['counts']['NOT_PLANNED']==4
    assert 'active_D_share' not in result['rows'][0]
