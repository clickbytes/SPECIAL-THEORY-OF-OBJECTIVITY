"""Numerical accounting and guard checks for the measured scratch trace."""
import json
from pathlib import Path
import numpy as np
import pytest
import bench

RESULT = json.loads((Path(__file__).parent/'result.json').read_text())


def test_complete_results():
    assert RESULT['protocol']==bench.digest((bench.HERE/'PROTOCOL.md').read_bytes())
    assert RESULT['code']==bench.digest((bench.HERE/'bench.py').read_bytes())
    assert len(RESULT['runs'])==11 and all(r['status']=='PASS' for r in RESULT['runs'])
    assert RESULT['summary']==json.loads(json.dumps(bench.summarize(RESULT['runs'])))
    assert RESULT['summary']['7']['inside']
    assert RESULT['summary']['8']['status']=='NUMERICAL_AGREEMENT_ONLY'


def test_trace_shape_and_g8_exclusion():
    s,b = bench.trace(8)
    with pytest.raises(AssertionError):
        bench.graph(s,b)
    for old,new in zip(bench.trace(7),(s,b)):
        np.testing.assert_array_equal(old,new[:len(old)])
    assert bench.graph(s[:43],b[:43]).shape==(216,2)


def test_endpoint_counts_and_memory():
    for row in RESULT['runs'][1:]:
        assert row['peak_vm_kib']<=3145728
        assert len(row['checks'])==2
        for key,x in row['checks'].items():
            assert x['lower']==1 and x['upper']>=2 and min(x['pivots'])>0
            assert row['monitors'][key]['calls']>=2
        for m in row['monitors'].values():
            assert len(m['held'])==m['ambiguous']<=m['calls']
            if 'guard_reasons' in m:
                assert sum(m['guard_reasons'].values())==m['ambiguous']


def test_shift_references():
    row = RESULT['runs'][0]
    assert row['prior_error']<1e-7
    for run in RESULT['runs'][1:6]:
        assert run['result']['lower']<row['gap']<run['result']['upper']
