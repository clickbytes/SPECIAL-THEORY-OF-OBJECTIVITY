"""Check actual native dependency recovery after a crash-separated parent state."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
import campaign
import campaign_cached
from growth_worker_v2 import recovery_cache_type


def test_recovery_at_cache_initialization(tmp_path):
    parent=dict(id='parent',kind='growth',experiments=['E5'],dependencies=[],task={})
    child=dict(id='child',kind='growth',experiments=['E5'],dependencies=['parent'],task={})
    blocked=dict(id='child',task=child,status='BLOCKED',reason='terminal non-COMPUTED prerequisite',
                 dependencies=[dict(id='parent',status='FAILED')])
    computed=dict(id='parent',task=parent,status='COMPUTED')
    with patch.object(campaign,'STATE',tmp_path):
        campaign.atomic(campaign.state_path(parent),computed)
        campaign.atomic(campaign.state_path(child),blocked)
        def state(row,revision):
            p=campaign.state_path(row)
            return json.loads(p.read_bytes()) if p.exists() else {'status':'PENDING'}
        with patch.object(campaign,'state',side_effect=state):
            cache=recovery_cache_type(campaign_cached.StateCache)([parent,child],'rev')
        assert cache.state(parent)['status']=='COMPUTED'
        assert cache.state(child)['status']=='PENDING'
        assert not campaign.state_path(child).exists()
        archives=list(tmp_path.glob('*.recovery.json'))
        assert len(archives)==1 and json.loads(archives[0].read_bytes())==blocked
