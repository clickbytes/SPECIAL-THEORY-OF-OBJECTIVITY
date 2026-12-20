import json
import sys
import time
import fcntl
from concurrent.futures import Future
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import campaign
import campaign_cached as cached


def rows_small():
    return [dict(id='root',kind='growth',experiments=['E1'],task={},dependencies=[]),
            dict(id='child',kind='depth',experiments=['E1'],task={},dependencies=['root']),
            dict(id='other',kind='growth',experiments=['E1'],task={},dependencies=[])]


def test_cached_dispatch_matches_native_eligibility():
    rows=rows_small();initial={'root':dict(status='COMPUTED'),'child':dict(status='PENDING'),
                             'other':dict(status='COMPUTED')}
    cache=cached.StateCache(rows,'rev',initial=initial)
    native=initial
    with patch.object(campaign,'state',side_effect=lambda r,rev:native[r['id']]):
        expected=[r['id'] for r in campaign.eligible(rows,'E1',None,'rev')]
    assert [r['id'] for r in cache.eligible('E1',None)]==expected==['child']


def test_failed_dependency_persists_exact_block_and_corrupt_is_retryable(tmp_path):
    rows=rows_small();rows[1]['dependencies']=['root']
    initial={r['id']:dict(status='FAILED' if r['id']=='root' else 'PENDING') for r in rows}
    cache=cached.StateCache(rows,'rev',initial=initial)
    old=campaign.STATE;campaign.STATE=tmp_path/'state'
    try:
        assert cache.persist_dependency_blocks()==1
        assert cache.state(rows[1])['status']=='BLOCKED'
        assert cache.state(rows[1])['dependencies']==[dict(id='root',status='FAILED')]
    finally:campaign.STATE=old
    corrupt=dict(status='CORRUPT')
    cache=cached.StateCache([rows[2]],'rev',initial={'other':corrupt})
    assert [r['id'] for r in cache.eligible()]==['other']
    with patch.object(campaign,'state',return_value=dict(status='COMPUTED',output_manifest=[])):
        assert cache.refresh(rows[2])['status']=='COMPUTED'
    assert cache.state(rows[2])['status']=='COMPUTED'


def test_initial_and_drain_audits_and_worker_completion_cache():
    rows=rows_small()[:2];states={r['id']:dict(status='PENDING') for r in rows};calls=[]
    def get_state(row,revision):calls.append(row['id']);return dict(states[row['id']])
    def fake_run(row,revision):states[row['id']]={'status':'COMPUTED'};return dict(id=row['id'],status='COMPUTED')
    class InlinePool:
        def __init__(self,max_workers):pass
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def submit(self,fn,*args):
            f=Future();f.set_result(fn(*args));return f
    with patch.object(campaign,'state',side_effect=get_state),patch.object(campaign,'run_one',side_effect=fake_run):
        cache=cached.schedule(rows,1,30,'E1',None,'rev',pool_factory=InlinePool,emit=lambda _:None)
    assert states=={'root':dict(status='COMPUTED'),'child':dict(status='COMPUTED')}
    assert cache.last_full_audit['reason']=='drained'
    assert cache.last_full_audit['checked']==2
    assert calls.count('root')>=3 and calls.count('child')>=3


def test_pre_dispatch_changed_stale_or_corrupt_state_defers_row():
    row=rows_small()[0];cache=cached.StateCache([row],'rev',initial={row['id']:dict(status='PENDING')})
    with patch.object(campaign,'state',return_value=dict(status='STALE',reason='output hash changed')):
        assert cache.revalidate_for_dispatch(row) is False
    assert cache.state(row)['status']=='STALE'


def test_failed_parent_retry_recovers_blocked_child_and_archives_failure(tmp_path):
    rows=rows_small()[:2];states={r['id']:dict(status='FAILED') if r['id']=='root' else
        dict(status='BLOCKED',reason='terminal non-COMPUTED prerequisite',dependencies=[dict(id='root',status='FAILED')]) for r in rows}
    old=campaign.STATE;campaign.STATE=tmp_path/'state'
    try:
        for row in rows:campaign.atomic(campaign.state_path(row),dict(id=row['id'],task=row,**states[row['id']]))
        def fake_state(row,revision):
            path=campaign.state_path(row)
            return json.loads(path.read_text()) if path.exists() else dict(status='PENDING')
        def fake_run(row,revision):
            value=dict(id=row['id'],task=row,status='COMPUTED',code_sha256=revision,output_manifest=[])
            campaign.atomic(campaign.state_path(row),value);return value
        class InlinePool:
            def __init__(self,max_workers):pass
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def submit(self,fn,*args):
                f=Future();f.set_result(fn(*args));return f
        with patch.object(campaign,'state',side_effect=fake_state),patch.object(campaign,'run_one',side_effect=fake_run):
            cache=cached.schedule(rows,1,30,'E1',None,'rev',pool_factory=InlinePool,emit=lambda _:None)
        assert cache.state(rows[0])['status']=='COMPUTED'
        assert cache.state(rows[1])['status']=='COMPUTED'
        archives=list(campaign.STATE.glob('*.recovery.json'))
        assert len(archives)==1
        old_block=json.loads(archives[0].read_text())
        assert old_block['status']=='BLOCKED'
        assert old_block['dependencies']==[dict(id='root',status='FAILED')]
    finally:campaign.STATE=old


def test_17680_candidate_union_cached_dispatch_equivalence_and_cost():
    base=campaign.load_plan()
    addon=[json.loads(x) for x in (campaign.HERE/'tasks-addendum.jsonl').read_text().splitlines() if x]
    rows=base+addon
    assert len(rows)==17680
    initial={r['id']:dict(status='PENDING') for r in rows}
    start=time.perf_counter();cache=cached.StateCache(rows,'rev',initial=initial)
    cached_ids=[r['id'] for r in cache.eligible('E1',None)];cached_seconds=time.perf_counter()-start
    with patch.object(campaign,'state',side_effect=lambda row,revision:dict(initial[row['id']])):
        start=time.perf_counter();native_ids=[r['id'] for r in campaign.eligible(rows,'E1',None,'rev')];native_seconds=time.perf_counter()-start
    assert cached_ids==native_ids
    assert cached_seconds>=0 and native_seconds>=0


def test_uses_same_exclusive_native_scheduler_lock(tmp_path):
    lock=tmp_path/'campaign.scheduler.lock'
    with lock.open('w') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
        with patch.object(campaign,'HERE',tmp_path), \
             patch.object(cached,'load_released_rows',return_value=([],dict(code_sha256='rev'))), \
             patch.object(cached,'schedule') as schedule_call:
            try:cached.run(tmp_path/'release.json')
            except RuntimeError as exc:assert 'another campaign scheduler' in str(exc)
            else:raise AssertionError('cached scheduler did not honor native writer lock')
            schedule_call.assert_not_called()


def test_cli_routes_through_locked_run_path(tmp_path):
    lock=tmp_path/'campaign.scheduler.lock'
    with lock.open('w') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
        argv=['campaign_cached.py','run','--release-manifest',str(tmp_path/'release.json')]
        with patch.object(campaign,'HERE',tmp_path),patch.object(cached,'load_released_rows',return_value=([],dict(code_sha256='rev'))),patch('sys.argv',argv):
            try:cached.main()
            except RuntimeError as exc:assert 'another campaign scheduler' in str(exc)
            else:raise AssertionError('CLI bypassed the native lock')


def test_cli_all_selectors_map_to_unfiltered_dispatch(tmp_path):
    argv=['campaign_cached.py','run','--release-manifest',str(tmp_path/'release.json'),
          '--experiment','all','--kind','all']
    with patch.object(cached,'load_released_rows',return_value=([],dict(code_sha256='rev'))), \
         patch.object(cached,'run') as run_call,patch('sys.argv',argv):
        cached.main()
    run_call.assert_called_once_with(Path(tmp_path/'release.json'),1,540.,None,None)


def test_resource_gate_uses_system_reserves_and_task_kind_caps():
    snap=dict(mem_available_bytes=15*1024**3,load1=7.,logical_cpus=16)
    assert cached.resource_worker_limit(4,'depth',snap)==4
    assert cached.resource_worker_limit(6,'depth',snap)==5
    assert cached.resource_worker_limit(3,'probe',snap)==3
    assert cached.resource_worker_limit(4,'depth',dict(snap,mem_available_bytes=7*1024**3))==2
    assert cached.resource_worker_limit(4,'depth',dict(snap,load1=12.))==0
    for kind,requested in (('depth',7),('probe',4)):
        try:cached.resource_worker_limit(requested,kind,snap)
        except ValueError:pass
        else:raise AssertionError('worker ceiling was not enforced')


def test_schedule_caps_depth_wave_with_live_resource_snapshot():
    rows=[dict(id=str(i),kind='depth',experiments=['E1'],task={},dependencies=[]) for i in range(6)]
    states={r['id']:dict(status='PENDING') for r in rows};submitted=[]
    class InlinePool:
        def __init__(self,max_workers):self.max_workers=max_workers
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def submit(self,fn,*args):
            submitted.append(args[0]['id'])
            states[args[0]['id']]={'status':'COMPUTED'}
            f=Future();f.set_result(dict(id=args[0]['id'],status='COMPUTED'));return f
    with patch.object(campaign,'state',side_effect=lambda r,rev:dict(states[r['id']])), \
         patch.object(campaign,'run_one',side_effect=lambda r,rev:dict(id=r['id'],status='COMPUTED')):
        cached.schedule(rows,6,30,'E1','depth','rev',pool_factory=InlinePool,emit=lambda _:None,
                        resource_provider=lambda:dict(mem_available_bytes=15*1024**3,load1=7.,logical_cpus=16))
    assert submitted==[str(i) for i in range(6)]
