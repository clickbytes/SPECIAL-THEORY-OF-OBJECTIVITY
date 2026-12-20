from graphlib import CycleError
import pytest
import dispatch as d


def test_baseline():
    plan=d.read()
    tasks=d.validate(plan)
    assert d.snapshot(plan)==dict(mg4_pending=453,mg5_pending=11542)
    assert d.ready(tasks,{})==['Q0']
    assert len(tasks)==33
    assert sum(len(n['requires']) for n in tasks.values())==62
    assert d.joint(tasks).count(' --> ')==62
    for role in 'QABC':
        assert d.brief(plan,tasks,role)==(d.HERE/(role+'.md')).read_text()


def test_independent_lanes():
    tasks=d.validate(d.read())
    approved={k:'ACCEPTED' for k in ('Q0','A1','A2','B1','B2','C1','C2','C3')}
    assert d.ready(tasks,dict(approved,A3='BLOCKED'))==['Q2','Q3']
    assert d.ready(tasks,dict(approved,A3='ACCEPTED',Q2='HELD',Q3='REJECTED'))==['Q1']
    assert d.ready(tasks,dict(approved,A3='BLOCKED',Q2='ACCEPTED',Q3='ACCEPTED'))==['B3','C4']


@pytest.mark.parametrize('bad',[{'A1':'ACCEPTED'},{'A7':'RUNNING'},{'Q0':'yes'},{'Y1':'ACCEPTED'}])
def test_bad_state(bad):
    with pytest.raises(ValueError):
        d.ready(d.validate(d.read()),bad)


def test_cycle_and_missing_gate():
    for key,needs,error in [('Q0',['B1'],CycleError),('A4',['A3'],AssertionError),
                            ('Q6',['Q5'],AssertionError),('B3',['B2','Q2','Q1'],AssertionError)]:
        plan=d.read()
        next(r for r in plan['nodes'] if r['id']==key)['requires']=needs
        with pytest.raises(error):
            d.validate(plan)


def test_duplicate_artifacts():
    plan=d.read()
    plan['nodes'][1]['artifact']=plan['nodes'][0]['artifact']
    with pytest.raises(AssertionError):
        d.validate(plan)
