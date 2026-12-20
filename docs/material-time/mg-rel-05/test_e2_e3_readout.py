import json
from pathlib import Path
import numpy as np
import e2_e3_readout as readout
import campaign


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
    release=tmp_path/'release.json'; release.write_text(json.dumps({'code_sha256':'test'}))
    monkeypatch.setattr(campaign,'state',lambda row,revision: {'status':'COMPUTED'})
    result=readout.build_readout(tasks,tmp_path/'data',tmp_path/'state',release)
    assert result['counts']=={'COMPUTED':1,'MISSING':4}
    g3=result['rows'][0]
    assert g3['M']==216 and abs(g3['identity_residual'])<1e-14
    assert g3['cumulative_drift']['innovation']==.1


def test_metadata_age_strata_and_blocked_transfer(tmp_path):
    task={'kernel':'candidate','initial_graph':'path_2','schedule':'synchronous_generation'}
    row_path=tmp_path/'g3-base.json'
    row_path.write_text(json.dumps({'status':'COMPUTED','n':347,'local':{'interface':{},
      'cumulative_drift':{'innovation':None},'frozen_graph_interventions':{}}}))
    meta=row_path.with_name('g3-base.meta-v1.json')
    meta.write_text(json.dumps({'metadata_status':'COMPLETE'}))
    np.savez(meta.with_suffix('.npz'),event_ages=np.ones(4,dtype=int),
             event_parent_tags=np.array([0,1,1,0]),events=np.array([0,1,0,0]))
    row=readout.row_readout('x',task,3,row_path,meta)
    assert row['n']==347 and row['M']==432
    assert row['event_age_strata']['0']=={'count':4,'parent_tag_sum':2,'child_tag_sum':1,'changed':1}


def test_partial_row_is_in_progress_until_state_is_computed(tmp_path,monkeypatch):
    tasks=tmp_path/'tasks.jsonl'
    item={'id':'grow:partial','kind':'growth','experiments':['E3'],'task':{'root':0}}
    tasks.write_text(json.dumps(item)+'\n')
    folder=tmp_path/'data'/'partial'; folder.mkdir(parents=True)
    (folder/'g3-base.json').write_text(json.dumps({'status':'COMPUTED','n':174,'local':{'active_D_share':.5}}))
    release=tmp_path/'release.json'; release.write_text(json.dumps({'code_sha256':'test'}))
    monkeypatch.setattr(campaign,'state',lambda row,revision: {'status':'PENDING'})
    result=readout.build_readout(tasks,tmp_path/'data',tmp_path/'state',release)
    assert result['counts']['IN_PROGRESS']==1
    assert result['counts']['PENDING']==4
    assert 'active_D_share' not in result['rows'][0]
