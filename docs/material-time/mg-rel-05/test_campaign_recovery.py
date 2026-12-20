import json
import tempfile
import hashlib
import subprocess
import sys
import time
import numpy as np
import unittest
from concurrent.futures import Future
from pathlib import Path
from unittest.mock import patch

import campaign


class CampaignRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state_dir = Path(self.tmp.name)
        self.rows = [
            dict(id='parent', kind='growth', experiments=['E1'], task={}, dependencies=[]),
            dict(id='child', kind='depth', experiments=['E1'], task={}, dependencies=['parent']),
        ]
        self.state_patch = patch.object(campaign, 'STATE', self.state_dir)
        self.state_patch.start(); self.addCleanup(self.state_patch.stop)
        self.hash_patch=patch.object(campaign,'code_hash',return_value='test-hash');self.hash_patch.start();self.addCleanup(self.hash_patch.stop)
        self.manifest_patch=patch.object(campaign,'artifact_manifest',return_value=[]);self.manifest_patch.start();self.addCleanup(self.manifest_patch.stop)

    def test_make_plan_preserves_frozen_task_serialization(self):
        self.assertEqual(campaign.make_plan(),campaign.load_plan())

    def test_runtime_hash_ignores_analysis_files_and_tracks_runtime_changes(self):
        self.hash_patch.stop()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); names=('campaign.py','mechanisms.py','runner.py','diagnostics.py','scaling.py','PROTOCOL.md','models.json','seeds.json')
            for name in names:(root/name).write_text(name)
            with patch.object(campaign,'HERE',root),patch.object(campaign,'RUNTIME_FILES',names):
                original=campaign.code_hash()
                (root/'analysis.py').write_text('new analysis')
                self.assertEqual(campaign.code_hash(),original)
                (root/'runner.py').write_text('runtime change')
                self.assertNotEqual(campaign.code_hash(),original)

    def write_state(self, row, value):
        campaign.state_path(row).parent.mkdir(parents=True, exist_ok=True)
        campaign.state_path(row).write_text(json.dumps(value))

    def test_missing_and_corrupt_state_are_distinguished(self):
        self.assertEqual(campaign.state(self.rows[0])['status'], 'PENDING')
        campaign.state_path(self.rows[0]).write_text('{broken')
        self.assertEqual(campaign.state(self.rows[0])['status'], 'CORRUPT')

    def test_state_with_wrong_task_identity_is_corrupt(self):
        self.write_state(self.rows[0], dict(id='parent', task={'wrong': True}, status='COMPUTED'))
        self.assertEqual(campaign.state(self.rows[0])['status'], 'CORRUPT')

    def test_dependency_must_be_computed_before_child_is_eligible(self):
        self.assertEqual(campaign.eligible(self.rows, 'E1', 'depth'), [])
        self.write_state(self.rows[0], dict(id='parent', task=self.rows[0], status='FAILED'))
        self.assertEqual(campaign.eligible(self.rows, 'E1', 'depth'), [])
        self.write_state(self.rows[0], dict(id='parent', task=self.rows[0], status='COMPUTED', code_sha256='test-hash', output_manifest=[]))
        self.assertEqual([x['id'] for x in campaign.eligible(self.rows, 'E1', 'depth')], ['child'])

    def test_code_hash_change_marks_completed_state_stale(self):
        self.write_state(self.rows[0], dict(id='parent', task=self.rows[0], status='COMPUTED', code_sha256='old'))
        self.assertEqual(campaign.state(self.rows[0])['status'], 'STALE')

    def test_output_hash_change_marks_completed_state_stale(self):
        self.write_state(self.rows[0], dict(id='parent', task=self.rows[0], status='COMPUTED', code_sha256='test-hash', output_manifest=[]))
        self.manifest_patch.stop()
        self.manifest_patch=patch.object(campaign,'artifact_manifest',return_value=[dict(path='x',sha256='changed')])
        self.manifest_patch.start();self.addCleanup(self.manifest_patch.stop)
        self.assertEqual(campaign.state(self.rows[0])['status'],'STALE')

    def test_computed_task_is_not_admitted_again(self):
        self.write_state(self.rows[0], dict(id='parent', task=self.rows[0], status='COMPUTED', code_sha256='test-hash', output_manifest=[]))
        self.assertEqual(campaign.eligible(self.rows, 'E1', 'growth'), [])

    def test_terminal_dependency_persists_blocked_child_reason(self):
        parent, child = self.rows
        self.write_state(parent, dict(id='parent', task=parent, status='FAILED'))
        self.assertEqual(campaign.persist_dependency_blocks(self.rows), 1)
        blocked=campaign.state(child)
        self.assertEqual(blocked['status'], 'BLOCKED')
        self.assertEqual(blocked['dependencies'], [dict(id='parent', status='FAILED')])

    def test_scheduler_resumes_after_crash_before_atomic_state_write(self):
        class InlinePool:
            def __init__(self, max_workers): pass
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def submit(self, fn, *args):
                f=Future()
                try: f.set_result(fn(*args))
                except BaseException as e: f.set_exception(e)
                return f
        calls=[]
        def fake_run(row, revision):
            calls.append(row['id'])
            if len(calls)==1: raise RuntimeError('simulated process loss before checkpoint')
            result=dict(id=row['id'],task=row,status='COMPUTED',code_sha256=revision,output_manifest=[])
            campaign.atomic(campaign.state_path(row),result)
            return result
        with patch.object(campaign,'ProcessPoolExecutor',InlinePool), \
             patch.object(campaign,'code_hash',return_value='test-hash'), \
             patch.object(campaign,'run_one',side_effect=fake_run):
            campaign.schedule(self.rows,1,1,'E1',None)
            self.assertEqual(campaign.state(self.rows[0])['status'],'PENDING')
            campaign.schedule(self.rows,1,1,'E1',None)
        self.assertEqual(calls,['parent','parent','child'])
        self.assertEqual([campaign.state(r)['status'] for r in self.rows],['COMPUTED','COMPUTED'])

    def test_real_scheduler_subprocess_kill_and_restart_on_synthetic_queue(self):
        # Two actual interpreter processes exercise the scheduler's on-disk
        # state boundary. The first is killed during its synthetic job; resume
        # must execute and checkpoint it exactly once.
        root=Path(self.tmp.name); state_dir=root/'states'; script=root/'synthetic.py'
        script.write_text('''
import sys,time
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import campaign
campaign.STATE=Path(sys.argv[2])
campaign.code_hash=lambda:'synthetic-code'
campaign.artifact_manifest=lambda row:[]
row=dict(id='synthetic-parent',kind='growth',experiments=['E1'],task={},dependencies=[])
def fake_run(row,revision):
    if sys.argv[3]=='slow': time.sleep(20)
    marker=Path(sys.argv[2])/'attempts'; marker.parent.mkdir(parents=True,exist_ok=True)
    with marker.open('a') as f:f.write('run\\n')
    result=dict(id=row['id'],task=row,status='COMPUTED',code_sha256=revision,output_manifest=[])
    campaign.atomic(campaign.state_path(row),result); return result
campaign.run_one=fake_run
campaign.schedule([row],1,60,'E1',None)
''')
        module_dir=str(Path(campaign.__file__).resolve().parent)
        first=subprocess.Popen([sys.executable,str(script),module_dir,str(state_dir),'slow'])
        time.sleep(.8);first.kill();first.wait(timeout=5)
        resumed=subprocess.run([sys.executable,str(script),module_dir,str(state_dir),'fast'],capture_output=True,text=True,timeout=10)
        self.assertEqual(resumed.returncode,0,resumed.stderr)
        self.assertEqual((state_dir/'attempts').read_text().splitlines(),['run'])
        state=json.loads(next(state_dir.glob('*.json')).read_text())
        self.assertEqual(state['status'],'COMPUTED')

    def test_release_accepts_candidate_union_and_rejects_family52_and_bad_dependency(self):
        here=campaign.HERE
        def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
        original=campaign.PLAN
        addendum=here/'tasks-addendum.jsonl'
        if not addendum.exists(): self.skipTest('coordinator addendum candidate not available')
        with tempfile.TemporaryDirectory(dir=here) as tmp:
            tmp=Path(tmp); altered=tmp/'addendum.jsonl'; manifest_path=tmp/'release.json'
            base=campaign.load_plan(); extra=[json.loads(x) for x in addendum.read_text().splitlines() if x.strip()]
            def write_manifest(extra_rows):
                altered.write_text(''.join(json.dumps(x,sort_keys=True)+'\n' for x in extra_rows))
                value=dict(version=1,stage='pilot',release_id='synthetic-test',
                    ledger_files=[dict(path='tasks.jsonl',sha256=digest(original)),dict(path=f'{tmp.name}/{altered.name}',sha256=digest(altered))],
                    inputs=[dict(path=n,sha256=digest(here/n)) for n in ('models.json','seeds.json')],
                    source_files=[dict(path=n,sha256=digest(here.parents[2]/n)) for n in campaign.REQUIRED_SOURCE_FILES] +
                                 [dict(path='docs/material-time/mg-rel-05/'+n,sha256=digest(here/n)) for n in ('mechanisms.py','runner.py','diagnostics.py','scaling.py')],
                    code_sha256=campaign.code_hash())
                manifest_path.write_text(json.dumps(value))
            write_manifest(extra)
            rows,_=campaign.validate_release(manifest_path,base)
            self.assertEqual(len(rows),17680)
            family52=json.loads(json.dumps(extra)); family52[0]['task']['family']=52; family52[0]['task']['history']=401
            write_manifest(family52)
            with self.assertRaisesRegex(ValueError,'non-pilot'): campaign.validate_release(manifest_path,base)
            baddep=json.loads(json.dumps(extra)); baddep[0]['dependencies']=['absent-parent']
            write_manifest(baddep)
            with self.assertRaisesRegex(ValueError,'unknown task dependency'): campaign.validate_release(manifest_path,base)

    def test_isolated_g3_growth_metadata_probes_and_scheduler_artifact_audit(self):
        import mechanisms as m
        import runner, scaling
        data=self.state_dir/'data'; old_data=runner.DATA; old_here=campaign.HERE; old_state=campaign.STATE
        runner.DATA=data; campaign.HERE=self.state_dir; campaign.STATE=self.state_dir/'isolated-state'
        self.addCleanup(setattr,runner,'DATA',old_data); self.addCleanup(setattr,campaign,'HERE',old_here); self.addCleanup(setattr,campaign,'STATE',old_state)
        # Family/history values name only a synthetic namespace; all output is
        # redirected into this test's temporary root and never touches pilot data.
        task=m.Task(family=50,history=208,root=0,kernel='candidate',grammar='TD')
        grow=dict(id='grow:'+task.key,kind='growth',experiments=['D03'],task=task.as_dict(),gmax=3,metrics='cheap',dependencies=[])
        revision=campaign.code_hash()
        self.manifest_patch.stop()
        original_config=runner.configure
        def synthetic_config(t):
            original_config(t)
            m.mg4.run.core.rng=lambda model,history,stream: np.random.default_rng(np.random.SeedSequence([991122,model,stream]))
        manifest=[]
        with patch.object(runner,'configure',side_effect=synthetic_config), \
             patch.object(m,'rng',side_effect=lambda t,stream,diagnostic=False: np.random.default_rng(np.random.SeedSequence([991122,int(stream),int(diagnostic)]))):
            variants=((task,'cheap'),(m.Task(family=50,history=208,root=0,kernel='candidate',grammar='TD',schedule='synchronous_generation'),'cheap'),
                      (m.Task(family=50,history=208,root=0,kernel='candidate',grammar='TD',initial_graph='path_2'),'cheap'),
                      (m.Task(family=50,history=208,root=1,kernel='candidate',grammar='TD',initial_graph='triangle'),'cheap'),
                      (m.Task(family=50,history=208,root=0,kernel='candidate',grammar='TD',schedule='synchronous_generation',initial_graph='path_2'),'cheap'),
                      (m.Task(family=50,history=208,root=1,kernel='candidate',grammar='TD',schedule='synchronous_generation',initial_graph='triangle'),'cheap'))
            for task,metrics in variants:
                grow=dict(id='grow:'+task.key,kind='growth',experiments=['D03'],task=task.as_dict(),gmax=3,metrics=metrics,dependencies=[])
                result=campaign.run_one(grow,revision)
                self.assertEqual(result['status'],'COMPUTED',result.get('error'))
                self.assertEqual(campaign.state(grow,revision)['status'],'COMPUTED')
                if metrics!='cheap':
                    continue
                folder=runner.task_folder(task)
                for tag in ('base','10'):
                    side=json.loads((folder/f'g3-{tag}.meta-v1.json').read_text())
                    self.assertEqual(side['schema_version'],1)
                    self.assertEqual(side['task_id'],task.key)
                    if tag=='10': self.assertEqual(side['metadata_status'],'BLOCKED_TRANSFER')
                    probe=dict(id=f'probe:{task.key}:g3:{tag}',kind='probe',experiments=['D03'],
                               task=task.as_dict(),generation=3,tag=tag,dependencies=[grow['id']])
                    observed=campaign.run_one(probe,revision)
                    self.assertEqual(observed['status'],'COMPUTED',observed.get('error'))
                    self.assertEqual(campaign.state(probe,revision)['status'],'COMPUTED')
                    record=json.loads(scaling.result_path(task,3,tag).read_text())
                    self.assertEqual(record['metadata_status'],'VERIFIED' if tag=='base' else 'BLOCKED_TRANSFER')
                manifest=campaign.artifact_manifest(grow)
            self.assertTrue(any('meta-v1.npz' in x['path'] for x in manifest))
            self.assertTrue(any('sequence-g3.json' in x['path'] for x in manifest))
            campaign.state_path(grow).unlink()
            resumed=campaign.run_one(grow,revision)
            self.assertEqual(resumed['status'],'COMPUTED')
            self.assertEqual(campaign.state(grow,revision)['status'],'COMPUTED')


if __name__ == '__main__':
    unittest.main()
