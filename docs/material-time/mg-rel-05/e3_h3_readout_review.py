"""Result-blind, schema-only E3/H3 statistical readout.

This module consumes an already materialized ``mgrel05.e2-e3-readout`` v1
bundle. It never opens campaign rows, states, release manifests, or schedulers.
Only family 50 E3 task metadata are admitted; confirm/holdout families are
excluded before their row payloads are inspected.
"""
from __future__ import annotations

from itertools import product
import json

import numpy as np

import mg5_stats as stats

SCHEMA='mgrel05.e2-e3-readout'
SCHEMA_VERSION=1
HISTORIES=tuple(range(201,209))
ROOTS=(0,1)
GENERATIONS=tuple(range(3,8))
BRANCHES=('plus','minus','zero')
CONTROLS=('shuffle','age_shuffle')
LAZY=.25
ACTIVE_MARGIN=.01
PROTOCOL_SHA256='0d7cedba76dc0d1a3113264c11e76c0e295e5c3a3d4806827694800e146ef1ce'
HYPOTHESES_SHA256='04011e315bbde869e6deee279ac1f581e463cf6155d6f2fb688cf76d564680b3'


def _finite(value):
    try:
        value=float(value)
        return value if np.isfinite(value) else None
    except (TypeError,ValueError):
        return None


def _condition(task):
    return tuple((key,task.get(key,default)) for key,default in (
        ('family',50),('q',50),('a',25),('b',25),('grammar','TD'),
        ('schedule','uniform_edge'),('initial_graph','single_edge')))


def _condition_name(condition):
    return ','.join(f'{key}={value}' for key,value in condition)


def _row_metrics(row):
    status=row.get('status','UNVERIFIED')
    out=dict(status=status,active_D_share=None,integrated_interface_mass=None,
             positive_mass=None,negative_mass=None,normalized_absolute_mass=None,
             cancellation_ratio=None,cancellation_status='UNAVAILABLE',
             delta=None,event_age_strata=row.get('event_age_strata'),
             row_sha256=row.get('row_sha256'),metadata_sha256=row.get('metadata_sha256'),
             matched_sequence_status=row.get('matched_sequence_status'),
             matched_sequence_validation=row.get('matched_sequence_validation'))
    if status!='COMPUTED':
        return out
    out['active_D_share']=_finite(row.get('active_D_share'))
    interface=row.get('interface') if isinstance(row.get('interface'),dict) else {}
    p=_finite(interface.get('positive_mass'));q=_finite(interface.get('negative_mass'))
    M=_finite(row.get('M'))
    out.update(positive_mass=p,negative_mass=q,delta=_finite(interface.get('delta')))
    if p is not None and q is not None:
        total=p+q
        if total==0:
            out['cancellation_status']='ZERO_DENOMINATOR'
        elif total>0:
            out['cancellation_ratio']=abs(p-q)/total
            out['cancellation_status']='COMPUTED'
        if M is not None and M>0:
            out['normalized_absolute_mass']=total/M
    exposure=row.get('cumulative_structure_exposure')
    if isinstance(exposure,dict):
        positive=_finite(exposure.get('positive'));negative=_finite(exposure.get('negative'))
        if positive is not None and negative is not None:
            out['integrated_interface_mass']=positive+negative
    return out


def _frozen_invariant(row):
    frozen=row.get('frozen_graph_interventions')
    if row.get('status')!='COMPUTED' or not isinstance(frozen,dict):
        return dict(status='UNVERIFIED',reason='computed row or frozen interventions missing')
    candidate=frozen.get('candidate') or {};plus=frozen.get('plus') or {};minus=frozen.get('minus') or {};zero=frozen.get('zero') or {}
    ref=_finite(candidate.get('delta'));p=_finite(plus.get('delta'));m=_finite(minus.get('delta'));z=_finite(zero.get('delta'))
    rates=[_finite(x.get('mean_offdiagonal_probability')) for x in (plus,minus,zero)]
    if ref is None or p is None or m is None or z is None or any(x is None for x in rates):
        return dict(status='UNVERIFIED',reason='required frozen delta or mean proposal rate missing')
    residuals=dict(plus=p-LAZY*ref,minus=m+LAZY*ref,zero=z,
                   common_mean_rate=max(rates)-min(rates),mean_rate=max(abs(x-LAZY) for x in rates))
    max_residual=max(abs(x) for x in residuals.values())
    sign_ok=(p==0 and m==0) if ref==0 else p*ref>0 and m*ref<0
    status='PASS' if max_residual<=1e-12 and sign_ok else 'FAIL'
    return dict(status=status,reference_delta=ref,residuals=residuals,
                max_abs_residual=max_residual,sign_reversal=bool(sign_ok),mean_offdiagonal_probability=rates)


def _two_sided_signflip(values):
    x=np.asarray(values,dtype=float);x=x[np.isfinite(x)]
    n=len(x)
    if n<2:return None
    observed=abs(float(np.mean(x)))
    if n<=20:
        means=[abs(float(np.mean(x*np.asarray(signs)))) for signs in product((-1.,1.),repeat=n)]
        return float(sum(v>=observed-1e-14 for v in means)/(2**n))
    rng=np.random.default_rng(907)
    signs=rng.choice((-1.,1.),size=(100_000,n))
    simulated=np.abs((signs*x).mean(axis=1))
    return float((1+np.sum(simulated>=observed))/(1+len(simulated)))


def _family_summary(name,values,histories,*,replicates,seed):
    names=list(values)
    matrix=np.asarray([[values[key].get(h,np.nan) for key in names] for h in histories],dtype=float)
    p_values={}
    for i,key in enumerate(names):p_values[key]=_two_sided_signflip(matrix[:,i])
    adjusted=stats.holm_adjust([1. if p_values[key] is None else p_values[key] for key in names]) if names else np.asarray([])
    holm={key:float(p) for key,p in zip(names,adjusted)}
    columns={key:dict(estimate=None,lower=None,upper=None,complete_blocks=int(np.isfinite(matrix[:,i]).sum()),
                      missing_blocks=int((~np.isfinite(matrix[:,i])).sum()),
                      missing_histories=[h for h,v in zip(histories,matrix[:,i]) if not np.isfinite(v)],
                      exact_two_sided_signflip_p=p_values[key],holm_adjusted_p=holm[key],
                      status='UNAVAILABLE_INSUFFICIENT_BLOCKS') for i,key in enumerate(names)}
    complete=np.isfinite(matrix).all(axis=1)
    bootstrap=None
    if matrix.shape[1] and int(complete.sum())>=2:
        result=stats.paired_block_bootstrap(matrix,replicates=replicates,seed=seed)
        bootstrap=dict(status='COMPUTED',complete_histories=[h for h,ok in zip(histories,complete) if ok],
                       missing_histories=[h for h,ok in zip(histories,complete) if not ok],
                       complete_blocks=result.complete_blocks,missing_blocks=result.missing_blocks,
                       simultaneous_critical=result.simultaneous_critical,replicates=replicates,
                       method=result.method)
        for i,key in enumerate(names):
            columns[key].update(estimate=float(result.estimate[i]),lower=float(result.lower[i]),upper=float(result.upper[i]),
                                status='COMPUTED_WHOLE_HISTORY_BOOTSTRAP')
    else:
        bootstrap=dict(status='UNAVAILABLE_INSUFFICIENT_COMPLETE_HISTORY_BLOCKS',
                       complete_histories=[h for h,ok in zip(histories,complete) if ok],
                       missing_histories=[h for h,ok in zip(histories,complete) if not ok],
                       complete_blocks=int(complete.sum()),missing_blocks=int((~complete).sum()),replicates=replicates)
    return dict(name=name,contrast_count=len(names),familywise_method='Holm exact two-sided paired sign-flip p-values',
                bootstrap=bootstrap,contrasts=columns,
                missing_p_values_filled_with_one=True)


def summarize_readout(bundle,*,histories=HISTORIES,bootstrap_replicates=10_000,seed=920):
    """Aggregate a checked schema bundle without touching raw campaign files."""
    if bundle.get('schema')!=SCHEMA or bundle.get('schema_version')!=SCHEMA_VERSION:
        raise ValueError(f'expected {SCHEMA} v{SCHEMA_VERSION}')
    histories=tuple(int(h) for h in histories)
    if len(set(histories))!=len(histories) or len(histories)<2:
        raise ValueError('unique whole-history denominator with at least two blocks required')
    if bootstrap_replicates<10_000:raise ValueError('whole-history bootstrap requires at least 10,000 replicates')

    task_map={};excluded=0
    for item in bundle.get('tasks',[]):
        task=item.get('task') or {}
        if 'E3' not in item.get('experiments',[]) or item.get('kind')!='growth' or int(task.get('family',-1))!=50:
            excluded+=1
            continue
        task_map[item.get('id')]=item
    raw=[];slot={};invariants=[];seen_task_generations=set()
    conditions=set()
    for record in bundle.get('rows',[]):
        item=task_map.get(record.get('task_id'))
        if item is None:continue
        task=item.get('task') or {};generation=int(record.get('generation',-1))
        if generation not in GENERATIONS:continue
        seen_task_generations.add((item.get('id'),generation))
        condition=_condition(task);conditions.add(condition)
        state=item.get('scheduler_status','UNVERIFIED')
        status=record.get('status','UNVERIFIED')
        if state!='COMPUTED' and status=='COMPUTED':status='UNVERIFIED_STATE_NOT_COMPUTED'
        governed=dict(record,status=status)
        metrics=_row_metrics(governed)
        inv=_frozen_invariant(governed)
        task_info=dict(task_id=item.get('id'),condition=condition,history=int(task.get('history',-1)),
                       root=int(task.get('root',-1)),generation=generation,kernel=task.get('kernel'),
                       match_kernel=task.get('match_kernel'),scheduler_status=state)
        raw_record={**task_info,**metrics,'frozen_invariant':inv,
                    'matched_block_strata':record.get('matched_block_strata'),
                    'matched_sequence_info_sha256':record.get('matched_sequence_info_sha256'),
                    'matched_sequence_sha256':record.get('matched_sequence_sha256')}
        raw.append(raw_record)
        key=(condition,task_info['history'],task_info['root'],generation,task_info['kernel'],task_info['match_kernel'])
        if key in slot:raise ValueError(f'duplicate E3 readout cell {key}')
        slot[key]=raw_record
        if task_info['kernel'] in BRANCHES:invariants.append(inv)

    for task_id,item in task_map.items():
        task=item.get('task') or {};condition=_condition(task);conditions.add(condition)
        for generation in GENERATIONS:
            if (task_id,generation) in seen_task_generations:continue
            status='NOT_PLANNED' if generation>int(item.get('gmax',7)) else 'MISSING'
            raw_record=dict(task_id=task_id,condition=condition,history=int(task.get('history',-1)),
                root=int(task.get('root',-1)),generation=generation,kernel=task.get('kernel'),
                match_kernel=task.get('match_kernel'),scheduler_status=item.get('scheduler_status','UNVERIFIED'),
                status=status,active_D_share=None,integrated_interface_mass=None,positive_mass=None,
                negative_mass=None,normalized_absolute_mass=None,cancellation_ratio=None,
                cancellation_status='UNAVAILABLE',delta=None,event_age_strata=None,
                frozen_invariant=dict(status='UNVERIFIED',reason='expected readout row absent'))
            raw.append(raw_record)
            key=(condition,raw_record['history'],raw_record['root'],generation,
                 raw_record['kernel'],raw_record['match_kernel'])
            if key in slot:raise ValueError(f'duplicate E3 readout cell {key}')
            slot[key]=raw_record
            if raw_record['kernel'] in BRANCHES:invariants.append(raw_record['frozen_invariant'])

    condition_order=sorted(conditions,key=str)
    families={name:{} for name in ('H3 primary sign-reversal and integrated interface mass',
                                  'K0 evolving midpoint control',
                                  'ordinary shuffle versus source branch',
                                  'age-stratified versus ordinary shuffle',
                                  'P/Q mass and imbalance')}
    def metric(condition,h,root,g,kernel,match,field):
        row=slot.get((condition,h,root,g,kernel,match))
        if row is None or row.get('status')!='COMPUTED':return np.nan
        value=row.get(field)
        return float(value) if value is not None and np.isfinite(value) else np.nan
    def add(family,name,fn,condition,root,g):
        families[family][name]={h:fn(h,condition,root,g) for h in histories}
    for condition in condition_order:
        cond_name=_condition_name(condition)
        for root in ROOTS:
            for g in GENERATIONS:
                for field,label in (('active_D_share','active_fraction'),('integrated_interface_mass','integrated_interface_mass')):
                    name=f'{cond_name}:plus-minus:{label}:r{root}:g{g}'
                    add('H3 primary sign-reversal and integrated interface mass',name,
                        lambda h,c,r,gen,field=field: metric(c,h,r,gen,'plus',None,field)-metric(c,h,r,gen,'minus',None,field),condition,root,g)
                    name=f'{cond_name}:zero-midpoint_residual:{label}:r{root}:g{g}'
                    add('K0 evolving midpoint control',name,
                        lambda h,c,r,gen,field=field: metric(c,h,r,gen,'zero',None,field)-.5*(metric(c,h,r,gen,'plus',None,field)+metric(c,h,r,gen,'minus',None,field)),condition,root,g)
                    for branch in BRANCHES:
                        name=f'{cond_name}:ordinary_shuffle-minus-{branch}:{label}:r{root}:g{g}'
                        add('ordinary shuffle versus source branch',name,
                            lambda h,c,r,gen,field=field,branch=branch: metric(c,h,r,gen,'shuffle',branch,field)-metric(c,h,r,gen,branch,None,field),condition,root,g)
                        name=f'{cond_name}:age_shuffle-minus-ordinary:{branch}:{label}:r{root}:g{g}'
                        add('age-stratified versus ordinary shuffle',name,
                            lambda h,c,r,gen,field=field,branch=branch: metric(c,h,r,gen,'age_shuffle',branch,field)-metric(c,h,r,gen,'shuffle',branch,field),condition,root,g)
                for field,label in (('positive_mass','P_mass'),('negative_mass','Q_mass'),
                                    ('normalized_absolute_mass','normalized_PplusQ'),('cancellation_ratio','imbalance')):
                    name=f'{cond_name}:plus-minus:{label}:r{root}:g{g}'
                    add('P/Q mass and imbalance',name,
                        lambda h,c,r,gen,field=field: metric(c,h,r,gen,'plus',None,field)-metric(c,h,r,gen,'minus',None,field),condition,root,g)

    family_results={name:_family_summary(name,columns,histories,replicates=bootstrap_replicates,
                                         seed=seed+i*101)
                    for i,(name,columns) in enumerate(families.items())}
    status_counts={}
    zero_denominator=[]
    for record in raw:
        status=record['status'];status_counts[status]=status_counts.get(status,0)+1
        if record['cancellation_status']=='ZERO_DENOMINATOR':
            zero_denominator.append(dict(task_id=record['task_id'],generation=record['generation'],
                                         history=record['history'],root=record['root']))
    invariant_counts={state:sum(x.get('status')==state for x in invariants) for state in ('PASS','FAIL','UNVERIFIED')}
    return dict(schema='mgrel05.e3-h3-statistical-readout',schema_version=1,
        input_schema=dict(name=SCHEMA,version=SCHEMA_VERSION),
        source_hashes=dict(protocol_md=PROTOCOL_SHA256,hypotheses_csv=HYPOTHESES_SHA256),
        scope=dict(family=50,experiment='E3',histories=list(histories),roots=list(ROOTS),generations=list(GENERATIONS),
                   conditions=[dict(condition=c,label=_condition_name(c)) for c in condition_order],
                   excluded_non_e3_non_growth_or_nonfamily50_tasks=excluded),
        preregistration=dict(h3_hypothesis='Sign reversal contrast and integrated interface mass; 0.01 active fraction and declared sign.',
            primary_orientation='K+ minus K−, reported two-sided because hypotheses.csv does not specify a signed evolving-outcome direction.',
            primary_families=['active_fraction plus-minus by root and g3-g7',
                              'integrated interface mass plus-minus by root and g3-g7'],
            active_fraction_margin=ACTIVE_MARGIN,
            frozen_invariant='On every observed graph/tag state: delta(K+) = +0.25 delta(candidate), delta(K−) = −0.25 delta(candidate), delta(K0)=0, and all three mean off-diagonal proposal probabilities equal 0.25.',
            shuffle_controls='Ordinary block shuffle and log2 age-stratified shuffle are separate fixed contrast families; age controls are never pooled with ordinary shuffle.',
            missing_policy='Missing, blocked, unverified, in-progress, not-planned, censored and zero-denominator records remain explicit; none are imputed as zero.'),
        row_status_counts=status_counts,zero_denominator_cells=zero_denominator,
        frozen_invariant_counts=invariant_counts,frozen_invariant_rows=invariants,
        families=family_results,raw_records=raw,
        bootstrap_replicates=bootstrap_replicates,bootstrap_seed=seed,
        independent_unit='whole history; roots and generations remain paired blocks within history',
        no_live_artifact_reads=True,no_family51_or_52_rows_read=True)
