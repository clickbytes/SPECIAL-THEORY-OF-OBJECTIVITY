import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e7_synthetic_diagnostics as diag


def test_leapfrog_discrete_invariant_and_synchronized_energy_converge_to_exact_k2():
    edges=np.asarray([[0,1]],dtype=int);x0=np.asarray([1.,0.]);v0=np.zeros(2)
    for kappa in (.5,1.,2.):
        runs=[diag.leapfrog_trace(2,edges,x0,v0,kappa=kappa,dt=dt,max_time=2.)
              for dt in (.125,.0625)]
        for run in runs:
            assert np.ptp(run['discrete_invariant'])<1e-12
        errors=[]
        L=np.asarray([[.5,-.5],[-.5,.5]])
        for run in runs:
            values=[]
            for time,field,velocity in zip(run['synchronized_times'],run['fields'][1:-1],run['synchronized_velocities']):
                exact_field,exact_velocity=diag.exact_wave(2,edges,x0,v0,kappa,time)
                exact_energy=exact_velocity@exact_velocity+kappa*(exact_field@L@exact_field)
                synchronized_energy=velocity@velocity+kappa*(field@L@field)
                values.append(abs(synchronized_energy-exact_energy)/exact_energy)
            errors.append(max(values))
        assert errors[1]<errors[0]/3.5
        assert errors[1]<.005


def test_front_arrival_intervals_right_censoring_and_tail_fraction():
    edges=np.asarray([(i,i+1) for i in range(4)],dtype=int)
    times=np.asarray([0.,1.,2.])
    fields=np.asarray([[1.,.1,.1,.1,.1],
                       [.8,.5,.1,.1,.1],
                       [.6,.5,.25,.1,.1]])
    result=diag.graph_front_tail(times,fields,edges,source=0,thresholds=(.2,))['0.2']
    arrivals=result['vertex_arrivals']
    assert arrivals[0]==dict(vertex=0,status='DETECTED',lower_time=0.,upper_time=0.)
    assert arrivals[1]==dict(vertex=1,status='DETECTED',lower_time=0.,upper_time=1.)
    assert arrivals[2]==dict(vertex=2,status='DETECTED',lower_time=1.,upper_time=2.)
    assert all(row['status']=='RIGHT_CENSORED' and row['lower_time']==2. and row['upper_time'] is None
               for row in arrivals[3:])
    assert result['detected']==3 and result['censored']==2
    assert result['shortest_path_front_radius']==[0,1,2]
    assert result['squared_amplitude_tail_fraction'][0]>0


def test_fixed_front_slope_fixtures_cover_ballistic_diffusive_free_and_unresolved():
    times=np.asarray([1.,2.,4.,8.,16.])
    for exponent in (1.,.5,.75):
        result=diag.fit_front_slope(times,times**exponent)
        assert result['status']=='ESTIMATED'
        assert result['exponent']==pytest.approx(exponent,abs=1e-12)
    censored=diag.fit_front_slope(times,[1.,2.,None,None,None])
    assert censored['status']=='UNRESOLVED' and censored['points']==2


def test_source_selection_compares_current_first_id_with_exact_and_seeded_rank():
    edges=np.asarray([(i,i+1) for i in range(9)],dtype=int)
    result=diag.source_selection_comparison(10,edges,max_sources=32,seed=910)
    assert result['current_linspace']['uniform_source']==0
    assert result['current_linspace']['peripheral']==0 or result['current_linspace']['peripheral']==9
    assert result['exact_all_vertex']['central'] in (4,5)
    assert result['uniform_semantics'].find('not the average')>=0
    again=diag.source_selection_comparison(10,edges,max_sources=4,seed=910)
    assert again['seeded_sample']['sample']==diag.source_selection_comparison(10,edges,max_sources=4,seed=910)['seeded_sample']['sample']
