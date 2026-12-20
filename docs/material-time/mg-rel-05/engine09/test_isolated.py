import json
from pathlib import Path
import sys
import tempfile

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import isolated as s


@pytest.mark.parametrize('bad',['','..','family51','family52','holdout','mg5scratch09-abcdefgh/..',
                                str(s.LAB/'data'),str(s.LAB/'state'),str(s.LAB/'PILOT-RELEASE.json')])
def test_paths(bad):
    with pytest.raises(ValueError):
        s.directory(bad)


def test_internal_gate():
    with pytest.raises(ValueError):
        s.process(s.LAB/'data',False)


def test_no_link_to_campaign():
    with tempfile.TemporaryDirectory(dir='/tmp') as tmp:
        link = Path('/tmp')/('mg5scratch09-'+Path(tmp).name[-8:])
        link.symlink_to(s.LAB)
        try:
            with pytest.raises(ValueError):
                s.directory(link.name)
        finally:
            link.unlink()


def test_linked_result_refused():
    with tempfile.TemporaryDirectory(prefix='mg5scratch09-',dir='/tmp') as tmp:
        root = Path(tmp)
        item = root/(s.plan()['base']['id']+'.json')
        item.symlink_to(s.LAB/'PILOT-RELEASE.json')
        with pytest.raises(ValueError,match='unsafe cache item'):
            s.process(root,True)


def test_false_receipt(monkeypatch):
    monkeypatch.setattr(s,'ANCHOR','0'*64)
    with pytest.raises(ValueError):
        s.plan()


def test_stable_and_separate_ids():
    specs = s.plan()
    assert specs==s.plan()
    assert specs['base']['id']!=specs['10']['id']
    assert all(v['id'].startswith('scratch09-') for v in specs.values())


def test_archived_rehearsal():
    archived = json.loads((HERE/'rehearsal.json').read_bytes())
    specs = s.plan()
    assert len(archived['results'])==2
    assert {r['descriptor']['fixture']['key'][-1] for r in archived['results']}==set(specs)
    for result in archived['results']:
        item = specs[result['descriptor']['fixture']['key'][-1]]
        assert item['descriptor']['fixture']==result['descriptor']['fixture']
        assert result['id']=='scratch09-'+s.sha(s.encode(result['descriptor']))
        s.sidecar.validate_gap(result['gap'])
