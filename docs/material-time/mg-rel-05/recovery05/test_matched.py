import json
from pathlib import Path
import sys
import pytest

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from recovery05.analyze05 import compute


def test_reproduction_and_bad_footprint():
    rows=json.loads((HERE/'observations.json').read_text())
    output=json.loads((HERE/'analysis.json').read_text())
    output.pop('input_sha256')
    assert compute(rows)==output
    local=next(r for r in rows if r['arm']=='local' and r['g']==3)
    local['switch_info']['switches'][0]['slots'][0]=9999
    with pytest.raises(ValueError,match='unmatched'):
        compute(rows)


def test_wrong_endpoint():
    rows=json.loads((HERE/'observations.json').read_text())
    far=next(r for r in rows if r['arm']=='far' and r['g']==3)
    far['switch_info']['switches'][0]['added'][0].reverse()
    with pytest.raises(ValueError,match='slot or orientation'):
        compute(rows)
