import json
from pathlib import Path
import shutil
import sys

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import verified
import sidecar


def test_resource_gate(monkeypatch):
    monkeypatch.setattr(verified.resource,'getrlimit',lambda limit: (-1,-1))
    assert verified.verified_gap(4,[(0,1),(1,2),(2,3)])['status']=='BLOCKED'
    monkeypatch.setattr(verified.resource,'getrlimit',lambda limit: (4096,4096))
    assert not verified.memory_ok(5,4)
    assert not verified.memory_ok(225001,225000)


@pytest.mark.parametrize('edges,status',[
    ([(0,1),(1,2),(2,0),(3,4)], 'UNRESOLVED'),
    ([(0,1),(1,2),(2,0),(3,1)], 'UNRESOLVED'),
    ([(0,1),(1,2),(2,3),(3,4),(1,0)], 'FAILED'),
    ([(0,1),(1,2),(2,3),(3,4),(4,4)], 'FAILED'),
])
def test_bad_graph(monkeypatch, edges, status):
    monkeypatch.setattr(verified,'memory_ok',lambda n,m: True)
    row=verified.verified_gap(5,edges)
    assert row['status']==status and row['gap'] is None


@pytest.mark.parametrize('n',[5,33,117])
def test_path(monkeypatch,n):
    monkeypatch.setattr(verified,'memory_ok',lambda n,m: True)
    row=verified.verified_gap(n,[(i,i+1) for i in range(n-1)])
    sidecar.validate_gap(row)
    assert row['gap']==pytest.approx(1-np.cos(np.pi/(n-1)),rel=1e-8)
    row['solves'][1]['null_alignment']=0.99
    with pytest.raises(ValueError):
        sidecar.validate_gap(row)


def test_wrong_modes(monkeypatch):
    monkeypatch.setattr(verified,'memory_ok',lambda n,m: True)
    def omit_zero(operator,**options):
        vals, vecs=np.linalg.eigh(operator.toarray())
        return vals[1:3], vecs[:,1:3]
    monkeypatch.setattr(verified,'eigsh',omit_zero)
    row=verified.verified_gap(5,[(0,1),(1,2),(2,3),(3,4)])
    assert row['status']=='UNRESOLVED' and row['gap'] is None


def test_factor_failure(monkeypatch):
    monkeypatch.setattr(verified,'memory_ok',lambda n,m: True)
    def fail(*args,**kwargs):
        raise MemoryError('simulated fill')
    monkeypatch.setattr(verified,'eigsh',fail)
    assert verified.verified_gap(3,[(0,1),(1,2)])['status']=='FAILED'


def test_receipt_recovery(tmp_path):
    for name in ('reference.json','fast.json'):
        shutil.copyfile(HERE/name, tmp_path/name)
    digest=sidecar.publish(tmp_path)
    assert sidecar.publish(tmp_path)==digest
    (tmp_path/'receipt.json').write_text('damaged')
    with pytest.raises(ValueError,match='conflicting receipt'):
        sidecar.publish(tmp_path)
    path=tmp_path/'fast.json'
    blob=json.loads(path.read_text())
    blob['runs'][0]['rows'][0]['digest']='altered'
    path.write_text(json.dumps(blob))
    with pytest.raises(ValueError,match='parity failure'):
        sidecar.publish(tmp_path)
    blob['runs'][0]['rows'].pop()
    with pytest.raises(ValueError,match='wrong worker'):
        sidecar.cells(blob,'fast')
