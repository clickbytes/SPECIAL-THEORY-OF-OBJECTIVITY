"""Numerical controls, exact checks and tests of the archived evidence."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import bridges
import certificate
import cumulative
import laws


def test_cuts_and_inertia():
    path = np.array([(0,1),(1,2),(2,3)])
    cycle = np.vstack([path,[3,0]])
    assert bridges.cut_volumes(path) == [1,1,3]
    assert bridges.cut_volumes(cycle) == []
    assert certificate.inertia(path,2,3)['below'] == 2
    assert certificate.inertia(cycle,2,3)['below'] == 1
    assert certificate.inertia(cycle,4,3)['below'] == 3
    with pytest.raises(ArithmeticError):
        certificate.inertia(path,1,2)  # threshold is an eigenvalue
    with pytest.raises(AssertionError):
        bridges.cut_volumes(np.array([(0,1),(2,3)]))


def test_matched_switch_inertia():
    # A single 4-slot block. Vertices can coincide across blocks in real inputs.
    local = np.array([(0,5),(1,4),(2,7),(3,6)])
    far = np.array([(0,6),(1,7),(2,4),(3,5)])
    assert bridges.change(local,far)==dict(replaced=4,touched=8,positive=2,negative=2)
    assert bridges.change(local,local)['replaced']==0
    with pytest.raises(AssertionError):
        bridges.change(local,np.array([(0,6),(1,7),(2,4),(3,4)]))


def test_mass_and_pure():
    ref = json.loads((HERE/'laws.json').read_text())
    assert laws.check_mass()==ref['ordered_mixed_checks']==554
    for kind in 'TD':
        check = laws.check_pure(kind)
        assert check['transitions']==ref['pure'][kind]['transitions']==1129
        assert check['max_update_error']<1e-10
    for d in (4,5):
        replay = laws.evaluate(d)
        assert replay['z_sign_counts']==[64,0,0]
        np.testing.assert_allclose(replay[3]['predicted'],replay[3]['observed'])
        np.testing.assert_allclose(replay[6]['predicted'],ref['passive'][f'REC0{d}']['6']['predicted'])
        assert replay[6]['observed'] is None


def test_cumulative():
    table = list(cumulative.rows())
    assert table[-1] == [279936,'0.00289555','0.06177376','0.00528946','0.06399168']
    assert float(table[3][1])>.10 and float(table[3][3])>.10
    assert float(table[5][2])<.10 and float(table[5][4])<.10
    assert table[0][1:] == ['0.75000000']*4


def test_outlier():
    with (HERE/'rec05-contrasts.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['mode']=='passive' and r['g']=='5']
    assert len(rows)==64 and sum(float(r['f64'])==0 for r in rows)==26
    assert [(r['history'],r['root']) for r in rows if float(r['log_gap'])<0]==[('12','1')]
    assert [(r['history'],r['root']) for r in rows if float(r['unavoidable'])>0]==[('20','1')]
    proof = json.loads((HERE/'certificate.json').read_text())
    assert len(proof)==12
    assert all(r['zero']==0 and r['below']==1+int('_far' in k) for k,r in proof.items())
