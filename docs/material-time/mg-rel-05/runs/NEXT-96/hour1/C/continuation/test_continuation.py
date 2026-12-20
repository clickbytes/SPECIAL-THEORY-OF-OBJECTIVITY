"""Small controls for archived replay, fixed scales and corruption handling."""
import json
import numpy as np
import pytest
import execute
from kernel import NS,archived,BASE,expand


def test_paired_slots():
    for h in (1,32):
        a,b = execute.streams(h),execute.streams(h)
        for x,y in zip(a,b,strict=True):
            np.testing.assert_array_equal(x,y)
        assert np.all((0<=a[0])&(a[0]<np.arange(216,46656,5)))
        assert np.all((0<=np.stack(a[1:]))&(np.stack(a[1:])<1))
    assert NS not in (0x4e394249,0x4e394250,0x52564335)


def test_archive_replay():
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as z:
        a = [np.random.default_rng([0x52564335,7,s]) for s in range(4)]
        slots = [a[0].integers(n) for n in range(1,1296,5)]
        noise = [gen.random(len(slots))[43:] for gen in a[1:]]
        for r in (0,1):
            edges,tags,births = expand(*archived(z,7,r,3),slots[43:],*noise)
            expected,bits = archived(z,7,r,4)
            np.testing.assert_array_equal(edges,expected)
            np.testing.assert_array_equal(tags,bits)
            np.testing.assert_array_equal(births,z[f'h7_r{r}_g4_control_births'][43:])


def test_write_once(tmp_path):
    p = tmp_path/'checkpoint'
    execute.store(p,b'old')
    execute.store(p,b'old')
    with pytest.raises(RuntimeError):
        execute.store(p,b'new')
    assert p.read_bytes()==b'old'


def test_invalid_record(tmp_path,monkeypatch):
    monkeypatch.setattr(execute,'POOL',tmp_path)
    (tmp_path/'h01.json').write_text(json.dumps(dict(record={},sha256='corrupted')))
    with pytest.raises(AssertionError):
        execute.history(1,None,None,np.arange(8))
