import sys
from pathlib import Path

import numpy as np
import pytest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pilot_review as review


def fixture_rows():
    rows=[]
    for history in review.HISTORIES:
        arms=[(r,k) for r in review.ROOTS for k in review.BRANCHES]+[(0,'pure_t'),(1,'pure_d')]
        for root,kernel in arms:
            g1='REFERENCE' if kernel in review.REFERENCES else ('PENDING' if history==208 and root==1 and kernel=='candidate' else 'PASS')
            row=dict(history=history,root=root,kernel=kernel,task_id=f'{history}-{root}-{kernel}',g1_status=g1,g1={},composition={},f64={})
            i=history-201
            for g in review.GENERATIONS:
                active=.44+(.01+.0007*i)*root+.001*i
                cumulative=.49+(.01+.001*i)*root+.0005*i
                row['composition'][str(g)]=dict(status='COMPUTED',active_D_share=active,cumulative_D_fraction=cumulative)
                row['f64'][str(g)]={'base':dict(status='COMPUTED',F64=.50+.0005*i),
                                    '10':dict(status='COMPUTED',F64=.35+.0005*i+(.01+.0003*i if kernel=='shuffle' else 0.))}
            rows.append(row)
    rows[0]['composition']['7']['active_D_share']=None
    return rows


def test_summarize_preserves_denominator_and_reports_exact_binomial_missingness():
    data=fixture_rows()
    for row in data:
        if row['kernel']=='candidate' and row['root']==0:
            for generation in ('6','7'):
                row['f64'][generation]['base']={'status':'PENDING','F64':None}
    result=review.summarize(data,bootstrap_replicates=10_000)
    assert result['denominator']['n']==8
    c=result['g1']['exact_binomial']['candidate:r1']
    assert (c['successes'],c['trials'],c['missing'])==(7,8,1)
    assert c['missing_as_failure'] is True
    assert c['statuses'][-1]=='PENDING'
    key='active_root_gap_g7:candidate'
    assert result['continuous']['missing_by_contrast'][key]==1
    assert result['continuous']['contrasts'][key]['complete_blocks']==7
    assert result['continuous']['holm_adjusted']
    assert result['continuous']['holm_adjusted']['f64_disturbance_reduction_g7:candidate:r0']==1.
    assert len(result['records'])==8*(len(review.ROOTS)*len(review.BRANCHES)+len(review.REFERENCES))


def test_report_json_conversion_handles_numpy_gate_scalars():
    import json
    payload={'ok':np.bool_(True),'count':np.int64(8),'value':np.float64(.25)}
    assert json.loads(json.dumps(payload,default=review._json_default))=={'ok':True,'count':8,'value':.25}


def test_directed_shuffle_minus_candidate_primary_is_separate_from_legacy_20():
    rows=fixture_rows()
    names,matrix=review.build_contrast_vectors(rows)
    r0=names.index('f64_candidate_minus_shuffle_10_g7:r0')
    primary=names.index('f64_shuffle_minus_candidate_10_g7:r0')
    assert np.allclose(matrix[:,primary],-matrix[:,r0])
    result=review.summarize(rows,bootstrap_replicates=10_000)
    assert len(result['continuous']['contrast_names'])==20
    assert len(result['primary_directed_family']['names'])==2
    assert result['primary_directed_family']['p_values']['f64_shuffle_minus_candidate_10_g7:r0']==pytest.approx(1/256)
    assert result['continuous']['exploratory_multiple_testing_limit'].find('0.15625')>=0


def test_primary_power_requires_both_equivalences_and_all_eight_g1_arms():
    summary=review.summarize(fixture_rows(),bootstrap_replicates=10_000)
    directed={name:.01 for name in review.PRIMARY_DIRECTED}
    equivalence={name:.10 for name in review.PRIMARY_EQUIVALENCE}
    probabilities={name:.99 for name in review.PRIMARY_G1}
    blocked=review.primary_power_plan(summary,directed_effects=directed,equivalence_margins=equivalence,
        g1_success_probabilities=probabilities,g1_lower_bound=.8,max_n=32,simulations=1000)
    assert blocked['status']=='POWER_UNAVAILABLE_INCOMPLETE_PILOT'
    assert blocked['confirm_n'] is None
    complete=fixture_rows()
    complete[0]['composition']['7']['active_D_share']=.44
    for row in complete:
        if row['g1_status']=='PENDING':row['g1_status']='PASS'
    complete_summary=review.summarize(complete,bootstrap_replicates=10_000)
    planned=review.primary_power_plan(complete_summary,directed_effects=directed,equivalence_margins=equivalence,
        g1_success_probabilities=probabilities,g1_lower_bound=.8,target_power=.80,max_n=32,simulations=1000)
    assert planned['status']=='COMPUTED'
    assert planned['family_size']==12
    assert planned['per_test_alpha']==pytest.approx(.05/12)
    assert planned['confirm_n']==32 and planned['blind_n']==32
    assert set(planned['component_power'])==({f'directed:{x}' for x in review.PRIMARY_DIRECTED} |
        {f'equivalence:{x}' for x in review.PRIMARY_EQUIVALENCE} | {f'g1:{x}' for x in review.PRIMARY_G1})


def test_collector_marks_absent_records_without_dropping_history(tmp_path):
    import mechanisms as m
    tasks=[m.Task(50,201,root=r,kernel=k,match_kernel=('candidate' if k=='shuffle' else None))
           for r in review.ROOTS for k in review.BRANCHES]
    states={'grow:'+t.key:{'status':'PENDING'} for t in tasks}
    records=review.collect_history(tmp_path,201,states)
    assert len(records)==len(review.ROOTS)*len(review.BRANCHES)+len(review.REFERENCES)
    assert all(r['g1_status'] in ('PENDING','UNAVAILABLE') for r in records if r['kernel'] in review.BRANCHES)
    assert all(r['g1_status']=='REFERENCE' for r in records if r['kernel'] in review.REFERENCES)
    assert all(r['composition']['7']['status']=='PENDING' for r in records)


def test_release_adapter_checks_exact_ledger_coverage_and_never_reads_pending_file(tmp_path):
    import campaign
    import mechanisms as m
    plan=campaign.load_plan()
    with patch.object(campaign,'validate_release',return_value=(plan,{'code_sha256':'frozen'})), \
         patch.object(campaign,'state',return_value={'status':'PENDING'}):
        rows,states,coverage=review.authorize_e1(tmp_path,tmp_path/'manifest.json','frozen')
    assert coverage['growth_tasks']==80 and coverage['depth_tasks']==752 and coverage['total_tasks']==832
    assert coverage['status_counts_by_kind']=={'growth':{'PENDING':80},'depth':{'PENDING':752}}
    task=m.Task(50,201,root=0,kernel='candidate')
    folder=tmp_path/task.key;folder.mkdir(parents=True)
    (folder/'g7-growth.json').write_text('{ malformed partial file')
    records=review.collect_history(tmp_path,201,states)
    candidate=next(r for r in records if r['root']==0 and r['kernel']=='candidate')
    assert candidate['composition']['7']['status']=='PENDING'
    assert len(rows)==832


def test_release_adapter_resolves_relative_data_root_before_state_validation(tmp_path, monkeypatch):
    import os
    import campaign
    plan=campaign.load_plan()
    monkeypatch.chdir(tmp_path.parent)
    relative=Path(os.path.relpath(tmp_path,tmp_path.parent))
    seen=[]
    def fake_state(row, frozen):
        seen.append(review.runner.DATA)
        return {'status':'PENDING'}
    with patch.object(campaign,'validate_release',return_value=(plan,{'code_sha256':'frozen'})), \
         patch.object(campaign,'state',side_effect=fake_state):
        rows,states,coverage=review.authorize_e1(relative,tmp_path/'manifest.json','frozen')
    assert seen and all(path==tmp_path.resolve() for path in seen)
    assert review.runner.DATA==review.runner.HERE/'data'
    assert coverage['status_counts']=={'PENDING':832}
    assert sum(sum(x.values()) for x in coverage['status_counts_by_history'].values())==832


def test_stale_artifact_hash_state_blocks_native_row_read(tmp_path):
    import campaign
    import mechanisms as m
    task=m.Task(50,201,root=0,kernel='candidate')
    row=dict(id='grow:'+task.key,kind='growth',experiments=['E1'],task=task.as_dict(),
             gmax=7,metrics='cheap',dependencies=[])
    old_state=campaign.STATE
    campaign.STATE=tmp_path/'state'
    try:
        path=campaign.state_path(row);path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(__import__('json').dumps(dict(id=row['id'],task=row,status='COMPUTED',
            code_sha256='frozen',output_manifest=[dict(path='old',sha256='old')])) )
        with patch.object(campaign,'code_hash',return_value='frozen'), \
             patch.object(campaign,'artifact_manifest',return_value=[dict(path='new',sha256='tampered')]):
            state=campaign.state(row,'frozen')
        assert state['status']=='STALE'
        data=tmp_path/'data';folder=data/task.key;folder.mkdir(parents=True)
        (folder/'g7-growth.json').write_text(__import__('json').dumps(dict(status='COMPUTED',D_count=1,total_substitutions=1,
            local=dict(active_D_share=.5))))
        record=next(r for r in review.collect_history(data,201,{row['id']:state})
                    if r['root']==0 and r['kernel']=='candidate')
        assert record['composition']['7']['status']=='STALE'
        assert record['composition']['7']['active_D_share'] is None
    finally:campaign.STATE=old_state


def test_power_plan_uses_explicit_effect_targets_and_protocol_floors():
    incomplete=review.summarize(fixture_rows(),bootstrap_replicates=10_000)
    blocked=review.power_plan(incomplete,target_effects={'cumulative_root_gap_g7:candidate':.10},
        equivalence_name='cumulative_root_gap_g7:candidate',equivalence_margin=.10,
        success_probability=.99,success_lower_bound=.8,max_n=128,simulations=1200,target_power=.80)
    assert blocked['status']=='POWER_UNAVAILABLE_INCOMPLETE_PILOT'
    assert blocked['scope']=='LEGACY_SINGLE_EQUIVALENCE_EXPLORATORY'
    complete=fixture_rows()
    complete[0]['composition']['7']['active_D_share']=.44
    for row in complete:
        if row['g1_status']=='PENDING':row['g1_status']='PASS'
    summary=review.summarize(complete,bootstrap_replicates=10_000)
    name='cumulative_root_gap_g7:candidate'
    plan=review.power_plan(summary,target_effects={name:.10},equivalence_name=name,
        equivalence_margin=.10,success_probability=.99,success_lower_bound=.8,
        max_n=128,simulations=1200,target_power=.80)
    assert plan['status']=='COMPUTED'
    assert plan['scope']=='LEGACY_SINGLE_EQUIVALENCE_EXPLORATORY'
    assert plan['confirm_n']>=32 and plan['blind_n']>=32
    assert plan['target_family_power']==pytest.approx(.8)
