import sys
from pathlib import Path

import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e1_growth_readout as e


def fixture_records():
    out=[]
    for h in range(201,209):
        for g in e.GENERATIONS:
            for kernel in e.PAIRED_BRANCHES:
                for root in (0,1):
                    share=.2+.03*(root)+.002*(h-201)+.001*(g-3)
                    record=dict(history=h,root=root,kernel=kernel,generation=g,active_D_share=share,
                        active_D_count=int(100*share),edge_count=100,cumulative_D_count=int((10+g)*share),
                        cumulative_events=10+g,cumulative_D_share=share)
                    if g==7 and kernel in ('candidate','shuffle'):
                        record['f64_10']=.4+.01*(h-201)+(.08 if kernel=='shuffle' else 0)+.02*root
                    out.append(record)
            for kernel,root in (('pure_t',0),('pure_d',1)):
                share=.01 if kernel=='pure_t' else .99
                forgen=dict(history=h,root=root,kernel=kernel,generation=g,active_D_share=share,
                    active_D_count=int(100*share),edge_count=100,cumulative_D_count=int((10+g)*share),
                    cumulative_events=10+g,cumulative_D_share=share)
                out.append(forgen)
    return out


def test_all_eight_histories_root_gaps_minority_and_f64_bootstrap():
    result=e.analyze(fixture_records(),reps=10000,seed=8)
    assert result['histories']==list(range(201,209))
    assert len(result['raw_per_history'])==8*5*10
    key='f64_10:shuffle-minus-candidate:both_roots'
    contrast=result['contrast_means_and_intervals'][key]
    assert contrast['mean']==pytest.approx(.08)
    assert contrast['n_histories']==8
    lo,hi=contrast['simultaneous_max_t_ci95']
    assert lo<=contrast['mean']<=hi
    assert result['minimum_minority_fractions_g7']['pure_t']['active']['minimum']==pytest.approx(.01)
    assert result['minimum_minority_fractions_g7']['pure_d']['active']['minimum']==pytest.approx(.01)


def test_bootstrap_is_reproducible_and_paired_by_history():
    data={h:{'a':h,'b':2*h} for h in range(8)}
    x,_=e._bootstrap_simultaneous(data,['a','b'],reps=1000,seed=123)
    y,_=e._bootstrap_simultaneous(data,['a','b'],reps=1000,seed=123)
    assert x==y
    assert x['b']['mean']==pytest.approx(2*x['a']['mean'])
