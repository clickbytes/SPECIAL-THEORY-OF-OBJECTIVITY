import sys
from pathlib import Path

import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e3_h3_readout_review as review


def synthetic_bundle():
    tasks=[];rows=[]
    kernels=[('plus',None),('minus',None),('zero',None),
             ('shuffle','plus'),('shuffle','minus'),('shuffle','zero'),
             ('age_shuffle','plus'),('age_shuffle','minus'),('age_shuffle','zero')]
    for history in (201,202,203):
        i=history-201
        for root in review.ROOTS:
            for kernel,match in kernels:
                ident=f'grow:synthetic-h{history}-r{root}-{kernel}-{match or "base"}'
                task=dict(family=50,history=history,root=root,q=50,a=25,b=25,grammar='TD',
                          schedule='uniform_edge',initial_graph='single_edge',kernel=kernel,match_kernel=match)
                tasks.append(dict(id=ident,task=task,kind='growth',experiments=['E3'],gmax=7,
                                  scheduler_status='COMPUTED'))
                for g in review.GENERATIONS:
                    branch_shift={'plus':.02,'minus':-.02,'zero':0.,'shuffle':0.01,'age_shuffle':.015}[kernel]
                    active=.4+.01*root+.001*i+.0001*g+branch_shift
                    exposure={'plus':.5,'minus':.4,'zero':.45,'shuffle':.46,'age_shuffle':.47}[kernel]+.01*i+.001*g
                    p=.12+.001*i+.0001*g+(.01 if kernel=='plus' else 0.)
                    q=.08+.002*i+.0002*g+(.01 if kernel=='minus' else 0.)
                    if kernel=='zero' and history==201 and root==0 and g==3:p=q=0.
                    frozen=dict(candidate=dict(delta=.2),
                                plus=dict(delta=.05,mean_offdiagonal_probability=.25),
                                minus=dict(delta=-.05,mean_offdiagonal_probability=.25),
                                zero=dict(delta=0.,mean_offdiagonal_probability=.25))
                    status='CENSORED' if kernel=='age_shuffle' and match=='plus' and history==203 and root==1 and g==5 else 'COMPUTED'
                    rows.append(dict(task_id=ident,generation=g,status=status,
                        n=4*g+2,M=5*g+1,active_D_share=active,
                        cumulative_structure_exposure=dict(positive=exposure*.6,negative=exposure*.4,
                            boundary=.001,net=.02),
                        interface=dict(positive_mass=p,negative_mass=q,
                            normalized_absolute_mass=(p+q)/(5*g+1),
                            cancellation_ratio=(abs(p-q)/(p+q) if p+q else None),delta=p-q),
                        frozen_graph_interventions=frozen,row_sha256=f'{ident}-{g}',
                        event_age_strata={'0':dict(count=3,parent_tag_sum=1,child_tag_sum=2,changed=1)}
                            if kernel=='age_shuffle' else None,
                        matched_sequence_status='AVAILABLE' if kernel in ('shuffle','age_shuffle') else None,
                        matched_block_strata={'0':dict(count=3,d_count=1)} if kernel=='age_shuffle' else None))
    tasks.append(dict(id='grow:synthetic-family52',task=dict(family=52,history=301,root=0,kernel='plus'),
                      kind='growth',experiments=['E3'],gmax=7,scheduler_status='COMPUTED'))
    rows.append(dict(task_id='grow:synthetic-family52',generation=7,status='COMPUTED',
                     active_D_share=999.,interface={'positive_mass':999.,'negative_mass':999.}))
    return dict(schema=review.SCHEMA,schema_version=review.SCHEMA_VERSION,tasks=tasks,rows=rows)


def test_synthetic_primary_h3_contrasts_controls_and_frozen_sign_invariants():
    result=review.summarize_readout(synthetic_bundle(),histories=(201,202,203),bootstrap_replicates=10_000)
    assert result['no_live_artifact_reads'] and result['no_family51_or_52_rows_read']
    assert result['scope']['excluded_non_e3_non_growth_or_nonfamily50_tasks']==1
    primary=result['families']['H3 primary sign-reversal and integrated interface mass']
    assert primary['contrast_count']==20
    key='family=50,q=50,a=25,b=25,grammar=TD,schedule=uniform_edge,initial_graph=single_edge:plus-minus:active_fraction:r0:g3'
    assert primary['contrasts'][key]['estimate']==pytest.approx(.04)
    assert primary['bootstrap']['complete_blocks']==3
    assert result['frozen_invariant_counts']=={'PASS':90,'FAIL':0,'UNVERIFIED':0}


def test_zero_denominator_censoring_age_control_and_pq_are_explicit():
    result=review.summarize_readout(synthetic_bundle(),histories=(201,202,203),bootstrap_replicates=10_000)
    zero=next(x for x in result['raw_records'] if x['history']==201 and x['root']==0 and
              x['generation']==3 and x['kernel']=='zero')
    assert zero['cancellation_status']=='ZERO_DENOMINATOR'
    assert zero['cancellation_ratio'] is None
    assert zero['positive_mass']==zero['negative_mass']==0
    age=result['families']['age-stratified versus ordinary shuffle']
    key='family=50,q=50,a=25,b=25,grammar=TD,schedule=uniform_edge,initial_graph=single_edge:age_shuffle-minus-ordinary:plus:active_fraction:r1:g5'
    assert age['contrasts'][key]['missing_histories']==[203]
    assert result['row_status_counts']['CENSORED']==1
    record=next(x for x in result['raw_records'] if x['task_id'].endswith('age_shuffle-plus') and
                x['history']==201 and x['root']==0 and x['generation']==3)
    assert record['event_age_strata']=={'0':dict(count=3,parent_tag_sum=1,child_tag_sum=2,changed=1)}
    assert result['families']['P/Q mass and imbalance']['contrast_count']==40


def test_wrong_schema_is_rejected_without_campaign_io():
    bundle=synthetic_bundle();bundle['schema']='other'
    with pytest.raises(ValueError,match='expected mgrel05.e2-e3-readout v1'):
        review.summarize_readout(bundle,histories=(201,202))
