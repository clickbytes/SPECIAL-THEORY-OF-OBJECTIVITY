import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pilot_geometry_review as r


def cond(**kw):
    base=dict(q=50,epsilon=25,a=25,b=25,kernel='candidate',grammar='A',schedule='uniform_edge',initial_graph='single_edge')
    base.update(kw);return base


def test_e4_grouping_missing_and_fixed_densification():
    records=[]
    for q in (25,50):
        for eps in (25,50):
            for h in (1,2):
                for root,share in ((0,.7),(1,.3)):
                    records.append(dict(id=f'{q}-{eps}-{h}-{root}',experiment='E4',condition=cond(q=q,epsilon=eps),
                        status='COMPUTED',history=h,root=root,generation=3,active_D_share=share,f64_10=.2*q/50))
                    records.append(dict(id=f'shuf-{q}-{eps}-{h}-{root}',experiment='E4',condition=cond(q=q,epsilon=eps,kernel='shuffle'),
                        status='COMPUTED',history=h,root=root,generation=3,active_D_share=share,f64_10=.3*q/50))
    records.append(dict(id='miss',experiment='E4',condition=cond(),status='BLOCKED',history=3,root=0,generation=3))
    out=r.review(dict(schema=r.SCHEMA,schema_version=1,records=records,expected_ids=['miss','absent']))
    assert out['E4']['groups'][0]['paired_history_count']==2
    assert out['E4']['missing'][0]['status']=='BLOCKED'
    assert out['E4_densification']['status']=='COMPUTED'
    assert out['missing_expected_ids']==['absent']


def test_densification_uses_paired_10pct_shuffle_minus_candidate_counterexample():
    rows=[]
    for q,fc,fs in ((0,.1,.8),(10,.2,.2)):
        for root,share in ((0,.6),(1,.4)):
            for kernel,f64 in (('candidate',fc),('shuffle',fs)):
                rows.append(dict(experiment='E4',condition=cond(q=q,epsilon=25,kernel=kernel),status='COMPUTED',
                    history=1,root=root,generation=3,active_D_share=share,f64_10=f64))
    result=r._densification(rows)
    assert result['status']=='COMPUTED'
    # Contrast changes from shuffle-candidate=.7 to 0; normalized by .10.
    assert result['selected'][0]['score']==pytest.approx(3.5)


def test_e5_holdout_common_curves_and_blind_c_is_not_read():
    records=[]
    for grammar in ('A','B','C'):
        for i,size in enumerate((100,200,400,800,1600)):
            raw_y=[2.,1.5,1.,.5] if grammar!='B' else [4.,3.,2.,1.]
            records.append(dict(id=f'{grammar}{size}',experiment='E5',condition=cond(grammar=grammar),status='COMPUTED',
                history=201,root=0,tag='base',generation=i+3,size=size,observable='dH',summary_value=2+3/size,
                raw_curve={'x':[8.,16.,32.,64.],'y':raw_y,'window':[True]*4}))
    out=r.review(dict(schema=r.SCHEMA,schema_version=1,records=records))['E5']
    assert out['blind']==[{'id':f'C{n}','status':'BLIND_NOT_READ'} for n in (100,200,400,800,1600)]
    assert out['groups'][0]['finite_size_fit']['status']=='COMPUTED'
    assert len(out['comparisons'])==5
    assert all(x['comparison']['status']=='DESCRIPTIVE_WITHIN_MARGIN' for x in out['comparisons'])
    factors={x['grammar']:x['value'] for x in out['normalization']['prefactors']}
    assert factors['B']==pytest.approx(2*factors['A'])


def test_e6_e7_censoring_and_missingness_retained():
    records=[dict(id='p',probe={'E6':{'tag_correlation_length':{'status':'COMPUTED','length':None,'length_status':'CENSORED'},
        'transport_crossover':{'status':'UNRESOLVED'},'relaxation':{'status':'FAILED'}},
        'propagation':{'sources':{'uniform':{'heat_arrival':[{'censored':4}],
            'wave':[{'rows':[{'relative_energy_residual':.01}]}], 'dt_halving':[{'relative_l2_difference':.02}]}}}}),
        dict(id='missing')]
    out=r.review(dict(schema=r.SCHEMA,schema_version=1,records=records))
    assert out['E6']['censored_count']==1
    assert out['E7']['censored_arrival_curves']==1
    assert out['E7']['records'][0]['sources']['uniform']['wave_energy_residual_max']==pytest.approx(.01)
    assert out['E7']['missing'][0]['status']=='MISSING_E7_PROPAGATION'


def test_cli_writes_new_output(tmp_path):
    inp=tmp_path/'in.json'; out=tmp_path/'out.json'
    inp.write_text(json.dumps(dict(schema=r.SCHEMA,schema_version=1,records=[])))
    r.main([str(inp),str(out)])
    assert json.loads(out.read_text())['schema']=='mgrel05.pilot-geometry-review'


def test_training_only_finite_size_curve_scaling_and_independent_ds_alternative():
    records=[]; sizes=(100,200,400,800,1600)
    for i,n in enumerate(sizes):
        for obs,val in (('dH',2.),('ds',1.6),('dw',2.)):
            if obs=='dH': x=np.array([8,16,32,64.])*np.sqrt(n); y=np.array([.02,.04,.06,.08])*n
            elif obs=='ds': x=np.array([8,16,32,64.])*n; y=np.array([.08,.06,.04,.02])/n
            else: x=np.array([8,16,32,64.])*n; y=np.array([.02,.04,.06,.08])*n
            if n==1600 and obs=='dH': y=y*2
            records.append(dict(id=f'{i}-{obs}',experiment='E5',condition=cond(grammar='A'),status='COMPUTED',
                history=201,root=0,tag='base',generation=i+3,size=n,observable=obs,summary_value=val,
                raw_curve={'x':x.tolist(),'y':y.tolist(),'window':[True]*4}))
    out=r.finite_size_scaling_curves(records)
    ctx=out['contexts'][0]
    assert ctx['identity_residual_ds_minus_2dH_over_dw']['mean']==pytest.approx(-.4)
    volume=[x for x in ctx['heldout_curve_checks'] if x['observable_scale']=='volume_over_N']
    assert len(volume)==1 and volume[0]['status']=='DESCRIPTIVE_OUTSIDE_10_PERCENT'
    assert volume[0]['common_x_domain'][0] < volume[0]['common_x_domain'][1]
    names={x['observable_scale'] for x in ctx['heldout_curve_checks']}
    assert {'return_NP','return_ds_aware'} <= names
    assert ctx['return_normalization_alternative']['comparison'].startswith('both reported')
