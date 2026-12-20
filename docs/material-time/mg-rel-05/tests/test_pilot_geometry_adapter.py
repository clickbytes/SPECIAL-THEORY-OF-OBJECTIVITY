import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pilot_geometry_adapter as a


def put_json(root, rel, obj):
    path=root/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(obj));return path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_stream_adapter_verifies_artifacts_and_skips_nonfamily_states(tmp_path):
    root=tmp_path; data=root/'data/f50-demo'; data.mkdir(parents=True)
    task50=dict(family=50,history=201,root=0,q=50,a=25,b=25,kernel='candidate',grammar='TD')
    task51=dict(task50,family=51,history=301)
    growth=dict(id='grow:f50-demo',kind='growth',experiments=['E4'],gmax=3,task=task50)
    outsider=dict(id='grow:f51-demo',kind='growth',experiments=['E4'],gmax=3,task=task51)
    ledger=root/'tasks.jsonl';ledger.write_text('\n'.join(map(json.dumps,(growth,outsider)))+'\n')
    ledger2=root/'tasks-addendum.jsonl';ledger2.write_text('')
    release=dict(stage='pilot',release_id='MG5-PILOT-20261220-01',ledger_files=[
        dict(path='tasks.jsonl',sha256=digest(ledger)),dict(path='tasks-addendum.jsonl',sha256=digest(ledger2))])
    put_json(root,'PILOT-RELEASE.json',release)
    for tag,share,f64 in [('base',.6,.5),('10',.4,.3)]:
        path=put_json(root,f'data/f50-demo/g3-{tag}.json',dict(status='COMPUTED',local={'active_D_share':share},bridges={'F64':f64}))
        if tag=='base': base=path
        else: ten=path
    state_id=hashlib.sha256(growth['id'].encode()).hexdigest()+'.json'
    state=dict(status='COMPUTED',output_manifest=[dict(path=f'data/f50-demo/g3-{tag}.json',size=p.stat().st_size,sha256=digest(p)) for tag,p in [('base',base),('10',ten)]])
    put_json(root,f'state/{state_id}',state)
    # This invalid outsider state would fail if family 51 artifacts were opened.
    put_json(root,f"state/{hashlib.sha256(outsider['id'].encode()).hexdigest()}.json",{"invalid":True})
    output=root/'bundle.json';summary=a.adapt(root,output);bundle=json.loads(output.read_text())
    assert summary['union_rows']==2 and summary['family50_rows']==1
    assert summary['expected_records']==summary['emitted_records']==1
    row=bundle['records'][0]
    assert row['active_D_share']==.6 and row['f64_base']==.5 and row['f64_10']==.3
    assert row['status']=='COMPUTED'


def test_missing_state_emits_expected_blocked_record(tmp_path):
    task=dict(family=50,history=201,root=0,q=50,a=25,b=25,kernel='candidate',grammar='TD')
    row=dict(id='grow:f50-missing',kind='growth',experiments=['E4'],gmax=3,task=task)
    ledger=tmp_path/'tasks.jsonl';ledger.write_text(json.dumps(row)+'\n')
    add=tmp_path/'tasks-addendum.jsonl';add.write_text('')
    put_json(tmp_path,'PILOT-RELEASE.json',dict(stage='pilot',release_id='MG5-PILOT-20261220-01',ledger_files=[
        dict(path='tasks.jsonl',sha256=digest(ledger)),dict(path='tasks-addendum.jsonl',sha256=digest(add))]))
    output=tmp_path/'out.json';summary=a.adapt(tmp_path,output);bundle=json.loads(output.read_text())
    assert summary['expected_records']==summary['emitted_records']==1
    assert bundle['records'][0]['status']=='MISSING_STATE'


def test_release_hash_mismatch_stops_before_state_access(tmp_path):
    ledger=tmp_path/'tasks.jsonl';ledger.write_text('')
    put_json(tmp_path,'PILOT-RELEASE.json',dict(stage='pilot',ledger_files=[dict(path='tasks.jsonl',sha256='0'*64)]))
    with pytest.raises(ValueError,match='hash mismatch'):
        a.adapt(tmp_path,tmp_path/'out.json')


def test_probe_adapter_emits_fixed_window_raw_curves_not_per_graph_normalized(tmp_path):
    key='f50-curve'; path=put_json(tmp_path,f'data/{key}/g3-probe-base.json',dict(n=1000,
        radii=[8,16,32,64],ball_volume=[8,16,32,64],times=[8,16,32,64],return_probability=[.02,.015,.012,.01],
        msd_graph_distance=[1,2,4,8],sampled_effective_diameter_q90=10,
        fits={name:{'estimate':1.,'status':'COMPUTED'} for name in ('dH','ds','dw')},
        propagation={'sources':{}},E6={}))
    row=dict(id='probe:f50-curve:g3:base',kind='probe',experiments=['E5'],generation=3,tag='base',
        task=dict(family=50,history=201,root=0,q=50,a=25,b=25,kernel='candidate',grammar='TD'))
    manifest={f'data/{key}/g3-probe-base.json':dict(size=path.stat().st_size,sha256=digest(path))}
    records=list(a._probe_records(tmp_path,row,manifest,'COMPUTED'))
    assert len(records)==3
    assert records[0]['curve_status']=='COMPUTED_RAW_UNNORMALIZED'
    assert records[0]['raw_curve']['window']==[True]*4
    assert records[0]['normalized_curve'] is None


def test_blind_grammar_c_state_is_never_opened(tmp_path):
    row=dict(id='probe:f50-blind:g7:base',kind='probe',experiments=['E5'],generation=7,tag='base',
        task=dict(family=50,history=401,root=0,q=50,a=25,b=25,kernel='candidate',grammar='C'))
    path=tmp_path/'state'/f"{hashlib.sha256(row['id'].encode()).hexdigest()}.json"
    path.parent.mkdir();path.write_text('{not valid json')
    records=list(a._row_records(tmp_path,row))
    assert len(records)==3 and all(x['status']=='BLIND_NOT_READ' for x in records)


import pytest
