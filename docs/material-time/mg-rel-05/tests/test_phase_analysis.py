import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import phase_analysis as p


def test_known_transition_binder_and_zero():
    assert p.binder(np.zeros(4))['status']=='UNRESOLVED'
    result=p.binder(np.array([-1.,-1.,1.,1.]))
    assert result['status']=='COMPUTED' and result['value']==pytest.approx(2/3)


def test_paired_root_and_tag_blocked():
    records=[dict(history=1,generation=3,root=0,D_count=8,n_edges=10),dict(history=1,generation=3,root=1,D_count=2,n_edges=10)]
    records=[dict(**x,active_D_share=x['D_count']/x['n_edges']) for x in records]
    r=p.summarize_histories(records)
    assert r['histories'][0]['root_gap']==pytest.approx(1.2)
    assert r['groups'][0]['paired_root_gap']['mean']==pytest.approx(1.2)
    assert r['histories'][0]['tag_correlation']['status']=='BLOCKED'


def test_finite_size_known_correction_and_heldout():
    n=np.array([100,200,400,800.]); y=2+3/n
    fit=p.finite_size_fit(n,y)
    assert fit['holdout_index']==3
    assert fit['models'][2]['prediction']==pytest.approx(y[-1])
    assert fit['models'][2]['holdout_error']==pytest.approx(0)


def test_active_share_and_conditions_are_not_pooled():
    rows=[]
    for q,share in ((50,.2),(60,.8)):
        rows += [dict(history=1,generation=3,root=r,q=q,kernel='candidate',active_D_share=share+r*.1,D_count=9,n_edges=10) for r in (0,1)]
    result=p.summarize_histories(rows)
    assert len(result['histories'])==2
    assert result['histories'][0]['root_gap']==pytest.approx(-.2)


def test_missing_active_share_is_not_reconstructed_from_cumulative_count():
    result=p.summarize_histories([dict(history=1,generation=3,root=0,D_count=8,n_edges=10)])
    assert result['missing'][0]['status']=='BLOCKED_ACTIVE_SHARE_MISSING'
    assert result['histories']==[]


def test_holdout_index_normalized_before_mask():
    n=np.array([100,200,400,800.]); y=2+3/n
    fit=p.finite_size_fit(n,y,holdout_index=-1)
    assert fit['holdout_index']==3
    assert fit['models'][2]['training_indices']==[0,1,2]


def test_densification_edge_ties_are_lexicographic():
    grid=np.zeros((2,2))
    chosen=p.densification_edges([0,1],[0,1],grid,grid,limit=2)
    assert [r['edge'] for r in chosen]==[[[0,0],[0,1]],[[0,0],[1,0]]]


def test_growth_only_tag_correlation_summary_and_blocked_rows():
    edges=np.array([(i,(i+1)%12) for i in range(12)])
    records=[dict(q=50,a=25,b=25,kernel='candidate',grammar='A',generation=3,history=h,root=0,
        metadata=dict(metadata_status='COMPLETE',n=12),arrays=dict(edges=edges,tags=(np.arange(12)//3)%2)) for h in (1,2)]
    records.append(dict(q=60,generation=3,history=1,root=0,metadata=dict(metadata_status='BLOCKED_TRANSFER')))
    out=p.summarize_growth_metadata(records)
    assert out['groups'][0]['n_histories']==2 and out['groups'][0]['fit_status']=='COMPUTED'
    assert out['blocked'][0]['status']=='BLOCKED_METADATA'


def test_curve_crossover_control():
    assert p.cross_grammar(np.ones(5),np.ones(5)*1.02)['status']=='DESCRIPTIVE_WITHIN_MARGIN'
    assert p.cross_grammar(np.ones(5),np.ones(5)*1.2)['status']=='DESCRIPTIVE_OUTSIDE_MARGIN'


def test_result_blind_competing_phase_models_hold_out_size():
    q=np.linspace(.1,.9,9); n=np.array([100,200,400,800.])
    y=np.array([np.abs(2*q-1)**(1+.2*i)+.01*i for i in range(len(n))])
    result=p.compare_phase_models(q,n,y,holdout_size=-1)
    assert result['status']=='COMPUTED' and result['holdout_index']==3
    assert len(result['models'])==4
    assert all(m.get('status') in ('DESCRIPTIVE_POINT_ERROR_ONLY','UNRESOLVED') for m in result['models'])


import pytest
