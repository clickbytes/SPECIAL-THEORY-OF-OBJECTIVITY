"""Focused decision and checkpoint tests. No new growth draws."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import replicate
from analysis import analyze


class ReplicationChecks(unittest.TestCase):
    def records(self):
        return [json.loads(p.read_text())['record'] for p in sorted((replicate.HERE/'history').glob('h*.json'))]

    def test_support_boundary_and_technical_hold(self):
        records=self.records()
        for x in records[120:]:
            x['eligible']=False
        result=analyze(records)
        self.assertEqual(result['decision'],'SUPPORTED_IN_TESTED_RANGE')
        records[119]['eligible']=False
        self.assertEqual(analyze(records)['decision'],'INCONCLUSIVE')
        records[119]['eligible']=True
        records[120]['errors']=['counterfactual eligibility failure']
        self.assertEqual(analyze(records)['decision'],'INCONCLUSIVE')

    def test_cycle_and_path(self):
        class Fixture(list):
            def tolist(self):
                return self
        self.assertEqual(replicate.bridges(Fixture([(0,1),(1,2),(2,0)]),3),(0,0.,0))
        self.assertEqual(replicate.bridges(Fixture([(0,1),(1,2)]),3),(2,.75,16))

    def test_quarantine_and_resume(self):
        record=self.records()[0]
        with tempfile.TemporaryDirectory() as tmp, patch.object(replicate,'HERE',Path(tmp)), \
             patch.object(replicate,'simulate',return_value=record) as calc:
            for _ in range(2):
                self.assertEqual(replicate.load_or_run(1,record['freeze_sha256']),record)
            self.assertEqual(calc.call_count,1)
            target=Path(tmp)/'history/h001.json'
            target.write_bytes(b'{')
            self.assertEqual(replicate.load_or_run(1,record['freeze_sha256']),record)
            self.assertEqual(calc.call_count,2)
            self.assertEqual(len(list(target.parent.glob('*.bad-*'))),1)


if __name__=='__main__':
    unittest.main()
