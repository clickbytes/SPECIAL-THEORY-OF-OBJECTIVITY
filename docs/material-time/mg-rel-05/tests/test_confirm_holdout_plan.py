import sys
from pathlib import Path

import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import confirm_holdout_plan as plan


def test_synthetic_proposal_separates_families_grammars_and_controls():
    proposal=plan.build_proposal(plan.synthetic_inputs())
    assert proposal['status']=='SYNTHETIC_TEST_ONLY'
    assert proposal['synthetic_test_only'] is True
    assert proposal['materialized'] is False
    confirm=proposal['confirm'];holdout=proposal['holdout']
    assert (confirm['family'],confirm['role'],confirm['n'])==(51,'confirmatory',32)
    assert (holdout['family'],holdout['role'],holdout['n'])==(52,'blind-holdout',32)
    assert confirm['generated_history_count']==holdout['generated_history_count']==1
    assert set(r['task']['history'] for r in confirm['tasks'])=={301}
    assert set(r['task']['history'] for r in holdout['tasks'])=={401}
    assert not (set(confirm['task_ids']) & set(holdout['task_ids']))
    cm=confirm['manifest_proposal'];hm=holdout['manifest_proposal']
    assert cm['family']==51 and hm['family']==52
    assert cm['status']==hm['status']=='NOT_MATERIALIZED'
    assert cm['ledger_path'] is hm['ledger_path'] is None
    assert cm['task_rows_sha256']!=hm['task_rows_sha256']
    assert {r['task']['grammar'] for r in confirm['tasks']} <= {'TD','A','B'}
    assert {r['task']['grammar'] for r in holdout['tasks']} == {'C','TD'}
    assert all(r['task']['grammar']=='C' for r in holdout['tasks'] if 'E5' in r['experiments'])
    assert all(r['task']['grammar']=='TD' for r in holdout['tasks'] if any(e in r['experiments'] for e in ('E1','E2','E3','E4')))
    assert {'E1','E2','E3','E4','E5','E6','E7'} <= {e for r in confirm['tasks'] for e in r['experiments']}
    assert {'E1','E2','E3','E4','E5','E6','E7'} <= {e for r in holdout['tasks'] for e in r['experiments']}
    assert {'depth','growth','probe'} <= {r['kind'] for r in confirm['tasks']}
    assert {'growth','probe'} <= {r['kind'] for r in holdout['tasks']}
    extensions=[r for r in confirm['tasks']+holdout['tasks'] if r['kind']=='growth_extension']
    assert extensions
    assert all((r['start_generation'],r['end_generation'],r['metrics'],r['include_cheap'])==(8,9,'growth',False) for r in extensions)
    assert all(any(e in r['experiments'] for e in ('E1','E2','E3','E4','E5')) for r in extensions)
    assert all(r['id']==_canonical_id(r) for r in confirm['tasks']+holdout['tasks'])
    assert all(set(r['dependencies'])<=set(confirm['task_ids']) for r in confirm['tasks'])
    assert all(set(r['dependencies'])<=set(holdout['task_ids']) for r in holdout['tasks'])
    assert set(tuple(p) for p in proposal['e4']['points_bp']) >= set(plan.E4_FIXED_POINTS_BP)


def _canonical_id(row):
    from mechanisms import Task
    key=Task(**row['task']).key
    if row['kind']=='growth':return 'grow:'+key
    if row['kind']=='depth':return f'depth:{key}:g{row["generation"]}:{row["tag"]}:{row["diagnostic"]}'
    if row['kind']=='growth_extension':return f'grow-ext:{key}:g8-g9'
    return f'probe:{key}:g{row["generation"]}:{row["tag"]}'


@pytest.mark.parametrize('which',('confirm_n','blind_n'))
def test_reserved_seed_range_blocks_n_over_99(which):
    values=plan.synthetic_inputs()
    values[which]=100
    with pytest.raises(plan.FamilyRangeBlocked,match='explicit approved new namespace addendum'):
        plan.build_proposal(values)


def test_n_over_99_requires_explicit_addendum_and_then_blocks_unimplemented_schema():
    values=plan.synthetic_inputs();values['confirm_n']=100
    values['namespace_addendum']=dict(status='APPROVED',sha256='3'*64,entropy=20261222,
        confirm_family=53,confirm_first_history=501,blind_family=54,blind_first_history=601)
    out=plan.build_proposal(values)
    assert out['status']=='BLOCKED_NAMESPACE_SCHEMA_EXTENSION'
    assert out['confirm'] is None and out['holdout'] is None
    assert out['namespace_addendum']['confirm_extension']==dict(family=53,first_history=501,count=1)
    assert 'versioned Task schema' in out['execution_notice']


def test_namespace_addendum_only_allocates_the_family_that_exceeds_99():
    values=plan.synthetic_inputs();values['blind_n']=100
    values['namespace_addendum']=dict(status='APPROVED',sha256='4'*64,entropy=20261222,
        blind_family=54,blind_first_history=601)
    out=plan.build_proposal(values)
    assert out['status']=='BLOCKED_NAMESPACE_SCHEMA_EXTENSION'
    assert out['namespace_addendum']['confirm_extension']==dict(family=None,first_history=None,count=0)
    assert out['namespace_addendum']['blind_extension']==dict(family=54,first_history=601,count=1)


def test_power_and_densification_must_be_frozen_and_hash_pinned():
    values=plan.synthetic_inputs();values['power_status']='PENDING'
    with pytest.raises(ValueError,match='must be frozen'):
        plan.build_proposal(values)
    values=plan.synthetic_inputs();values['protocol_sha256']='0'*64
    with pytest.raises(ValueError,match='protocol SHA-256 mismatch'):
        plan.build_proposal(values)


def test_invalid_or_duplicate_densification_points_are_rejected():
    values=plan.synthetic_inputs(e4_points_bp=((2500,7500),(2500,7500)))
    with pytest.raises(ValueError,match='duplicate densified E4 point'):
        plan.build_proposal(values)
    values=plan.synthetic_inputs(e4_points_bp=((10001,5000),))
    with pytest.raises(ValueError,match='lie in'):
        plan.build_proposal(values)


def test_sample_size_below_protocol_minimum_is_rejected():
    values=plan.synthetic_inputs();values['confirm_n']=31
    with pytest.raises(ValueError,match='n >= 32'):
        plan.build_proposal(values)


def test_family52_has_independent_td_baselines_complete_controls_and_size_checks():
    out=plan.build_proposal(plan.synthetic_inputs())['holdout']
    growth=[r for r in out['tasks'] if r['kind']=='growth']
    e1=[r['task'] for r in growth if 'E1' in r['experiments']]
    pairs={(t['root'],t['kernel']) for t in e1}
    assert {(0,'pure_t'),(1,'pure_d')} <= pairs
    assert {(root,kernel) for root in (0,1) for kernel in ('candidate','balanced','identity','shuffle')} <= pairs
    e2=[r['task'] for r in growth if 'E2' in r['experiments']]
    expected={(5,45),(12.5,37.5),(25,25),(37.5,12.5),(45,5),(0,0),(0,50),(50,0)}
    assert {(t['a'],t['b']) for t in e2} >= expected
    for pair in expected:
        assert {(t['root'],t['kernel']) for t in e2 if (t['a'],t['b'])==pair} >= {(root,kernel) for root in (0,1) for kernel in ('candidate','balanced','identity','shuffle')}
    e3=[r['task'] for r in growth if 'E3' in r['experiments']]
    assert {'plus','minus','zero'} <= {t['kernel'] for t in e3}
    assert {(t['root'],t['kernel'],t.get('match_kernel')) for t in e3} >= {
        (root,kernel,match) for root in (0,1)
        for kernel,match in [('plus',None),('minus',None),('zero',None),
            ('shuffle','plus'),('age_shuffle','plus'),('shuffle','minus'),('age_shuffle','minus'),
            ('shuffle','zero'),('age_shuffle','zero')]}
    e4=[r['task'] for r in growth if 'E4' in r['experiments']]
    assert {(round(t['q']*100),round(t['a']*100)) for t in e4} >= set(plan.E4_FIXED_POINTS_BP)
    ext=[r for r in out['tasks'] if r['kind']=='growth_extension']
    assert {'E1','E2','E3','E4','E5'} <= {e for row in ext for e in row['experiments']}
    assert all(row['metrics']=='growth' and row['include_cheap'] is False for row in ext)
    e5=[r['task'] for r in growth if 'E5' in r['experiments']]
    e5_c=[t for t in e5 if t['grammar']=='C']
    assert len(e5_c)==48
    assert {(t['root'],t['kernel']) for t in e5_c}=={(root,kernel) for root in (0,1) for kernel in ('candidate','balanced','identity','shuffle')}
    assert {t.get('schedule','uniform_edge') for t in e5_c}=={'uniform_edge','synchronous_generation'}
    assert {t.get('initial_graph','single_edge') for t in e5_c}=={'single_edge','path_2','triangle'}
