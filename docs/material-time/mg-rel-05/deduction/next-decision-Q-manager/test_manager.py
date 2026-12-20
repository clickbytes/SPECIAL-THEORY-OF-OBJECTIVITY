"""Parity of manager routing and phase selection without starting a writer."""
import sys
from pathlib import Path
import pytest

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
import continue_pilot as native
from manager import command

def test_worker_override_only():
    for stage in ('history','mixed','growth','probe'):
        original=native.command(stage)
        actual=command(native.command,stage,3,1)
        if stage=='growth':
            expected=original.copy()
            expected[expected.index('--workers')+1]='3'
            assert actual==expected
        else:
            assert actual==original
    with pytest.raises(ValueError):
        command(native.command,'confirm',3,1)


def test_hold_before_probe(capsys):
    assert command(native.command,'growth',3,1,True)[-1]=='3'
    with pytest.raises(SystemExit) as exc:
        command(native.command,'probe',3,1,True)
    assert exc.value.code==0
    assert 'probe_admission_held' in capsys.readouterr().out


def test_variant_route():
    expected=native.command('growth')
    expected[0]='/path/versioned/growth_worker.py'
    expected[-1]='3'
    assert command(native.command,'growth',3,1,True,'/path/versioned/growth_worker.py')==expected
