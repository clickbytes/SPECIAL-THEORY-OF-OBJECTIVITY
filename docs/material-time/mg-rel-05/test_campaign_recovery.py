import json
import tempfile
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


if __name__ == '__main__':
    unittest.main()
