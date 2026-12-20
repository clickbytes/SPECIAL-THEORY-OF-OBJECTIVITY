"""Result-blind E1 pilot aggregation; no scheduling or task execution.

Run only against a drained pilot checkpoint. Missing/blocked outputs stay in
the frozen history denominator. This module is deliberately outside runtime
stale detection and release-pinned inputs.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import json

import numpy as np
from scipy.stats import beta, norm

import diagnostics
import mechanisms as m
import mg5_stats as stats
import runner

HISTORIES=tuple(range(201,209))
ROOTS=(0,1)
BRANCHES=('candidate','balanced','identity','shuffle')
REFERENCES=('pure_t','pure_d')
GENERATIONS=(6,7)
TAGS=('base','10')
PRIMARY_DIRECTED=tuple(f'f64_shuffle_minus_candidate_10_g7:r{root}' for root in ROOTS)
PRIMARY_EQUIVALENCE=('active_root_gap_g7:candidate','cumulative_root_gap_g7:candidate')
PRIMARY_G1=tuple(f'{kernel}:r{root}' for kernel in BRANCHES for root in ROOTS)


def _read(path):
    try:
        return json.loads(path.read_text()),'COMPUTED'
    except FileNotFoundError:
        return None,'PENDING'
    except (OSError,ValueError,TypeError):
        return None,'CORRUPT'


def _metric(row, path, key):
    value,status=_read(path)
    if status!='COMPUTED':return None,status
    try:
        x=float(key(value))
        if not np.isfinite(x):return None,'UNVERIFIED'
        return x,'COMPUTED'
    except (KeyError,TypeError,ValueError,ZeroDivisionError):
        return None,'UNVERIFIED'


def _growth_metrics(task,g,authorized_status):
    if authorized_status!='COMPUTED':return dict(status=authorized_status,active_D_share=None,cumulative_D_fraction=None)
    path=runner.growth_row_path(task,g)
    row,status=_read(path)
    if status!='COMPUTED':return dict(status=status,active_D_share=None,cumulative_D_fraction=None)
    try:
        if row.get('status')!='COMPUTED':return dict(status=row.get('status','UNVERIFIED'),active_D_share=None,cumulative_D_fraction=None)
        active=float(row['local']['active_D_share'])
        cumulative=float(row['D_count'])/float(row['total_substitutions'])
        if not np.isfinite(active+cumulative):raise ValueError('nonfinite composition')
        return dict(status='COMPUTED',active_D_share=active,cumulative_D_fraction=cumulative,
                    growth_row_sha256=__import__('hashlib').sha256(path.read_bytes()).hexdigest())
    except (KeyError,TypeError,ValueError,ZeroDivisionError):
        return dict(status='UNVERIFIED',active_D_share=None,cumulative_D_fraction=None)


def _cheap_f64(task,g,tag,authorized_status):
    if authorized_status!='COMPUTED':return dict(status=authorized_status,F64=None)
    path=runner.cheap_path(task,g,tag)
    row,status=_read(path)
    if status!='COMPUTED':return dict(status=status,F64=None)
    if row.get('status')!='COMPUTED':return dict(status=row.get('status','UNVERIFIED'),F64=None)
    try:
        value=float(row['bridges']['F64'])
        if not np.isfinite(value):raise ValueError('nonfinite F64')
        return dict(status='COMPUTED',F64=value,
                    snapshot_sha256=row.get('snapshot_sha256'),
                    graph_sha256=row.get('graph_sha256'))
    except (KeyError,TypeError,ValueError):
        return dict(status='UNVERIFIED',F64=None)


def _g1_inputs(task,pure_t,row_states):
    missing=[];blocked=[];unverified=[]
    for arm in (task,pure_t):
        growth_id='grow:'+arm.key
        growth_status=row_states.get(growth_id,{}).get('status','PENDING')
        if growth_status!='COMPUTED':
            target=missing if growth_status=='PENDING' else blocked if growth_status in ('BLOCKED','FAILED') else unverified
            target.append(growth_id+':'+growth_status)
            continue
        for g in GENERATIONS:
            tags=('base',) if arm.kernel=='pure_t' else ('base','10','random')
            modes=('base',) if arm.kernel=='pure_t' else ('base','10')
            for tag in tags:
                ident=f'depth:{arm.key}:g{g}:{tag}:spectrum';status=row_states.get(ident,{}).get('status','PENDING')
                if status=='PENDING':missing.append(ident)
                elif status in ('BLOCKED','FAILED'):blocked.append(ident+':'+status)
                elif status!='COMPUTED':unverified.append(ident+':'+status)
            for tag in modes:
                ident=f'depth:{arm.key}:g{g}:{tag}:modes';status=row_states.get(ident,{}).get('status','PENDING')
                if status=='PENDING':missing.append(ident)
                elif status in ('BLOCKED','FAILED'):blocked.append(ident+':'+status)
                elif status!='COMPUTED':unverified.append(ident+':'+status)
    return dict(missing=missing,blocked=blocked,unverified=unverified)


def _collect_history(history: int,row_states) -> list[dict]:
    out=[]
    arms=[(root,kernel) for root in ROOTS for kernel in BRANCHES]+[(0,'pure_t'),(1,'pure_d')]
    for root,kernel in arms:
            pure= m.Task(50,history,root=0,kernel='pure_t')
            task=m.Task(50,history,root=root,kernel=kernel,match_kernel=('candidate' if kernel=='shuffle' else None))
            row=dict(history=history,root=root,kernel=kernel,task_id=task.key,
                     g1_status='REFERENCE' if kernel in REFERENCES else 'PENDING',
                     g1={},composition={},f64={})
            for g in GENERATIONS:
                task_state=row_states.get('grow:'+task.key,{}).get('status','PENDING')
                row['composition'][str(g)]=_growth_metrics(task,g,task_state)
                row['f64'][str(g)]={tag:_cheap_f64(task,g,tag,task_state) for tag in TAGS}
            if kernel in BRANCHES:
                prereq=_g1_inputs(task,pure,row_states)
                if prereq['missing']:
                    row['g1_status']='PENDING';row['g1']={'prerequisites':prereq}
                elif prereq['blocked']:
                    row['g1_status']='BLOCKED';row['g1']={'prerequisites':prereq}
                elif prereq['unverified']:
                    row['g1_status']='UNVERIFIED';row['g1']={'prerequisites':prereq}
                else:
                    try:
                        gate=diagnostics.full_gate(task,pure_t=pure)
                        row['g1_status']=gate.get('status','UNVERIFIED')
                        row['g1']=gate
                    except (OSError,ValueError,KeyError,AssertionError) as exc:
                        row['g1_status']='UNVERIFIED';row['g1']={'reason':repr(exc)}
            out.append(row)
    return out


def collect_history(data_root: Path, history: int, row_states) -> list[dict]:
    """Collect one history and restore runner state even on parse errors."""
    previous=runner.DATA
    # runner.task_folder() feeds paths into campaign's artifact validator,
    # which requires a path under the absolute campaign root. Resolve here
    # so CLI-relative roots behave exactly like absolute roots.
    runner.DATA=Path(data_root).resolve()
    try:return _collect_history(history,row_states)
    finally:runner.DATA=previous


def authorize_e1(data_root: Path, release_manifest: Path, revision: str|None=None):
    """Authorize reads only for E1 rows whose campaign state is COMPUTED."""
    import campaign
    rows,manifest=campaign.validate_release(release_manifest,campaign.load_plan())
    frozen=manifest['code_sha256']
    if revision is not None and revision!=frozen:raise ValueError('requested revision differs from frozen release code hash')
    e1=[r for r in rows if 'E1' in r.get('experiments',[])]
    growth=[r for r in e1 if r['kind']=='growth']
    depth=[r for r in e1 if r['kind']=='depth']
    if len(growth)!=80 or len(depth)!=752 or len(e1)!=832:
        raise ValueError(f'wrong frozen E1 ledger coverage: growth={len(growth)} depth={len(depth)} total={len(e1)}')
    if len({r['id'] for r in e1})!=832:raise ValueError('duplicate E1 task IDs in release union')
    previous=runner.DATA;runner.DATA=Path(data_root).resolve()
    try:states={r['id']:campaign.state(r,frozen) for r in e1}
    finally:runner.DATA=previous
    status_counts={k:sum(v['status']==k for v in states.values()) for k in sorted({v['status'] for v in states.values()})}
    by_kind={kind:{status:sum(r['kind']==kind and states[r['id']]['status']==status for r in e1)
                   for status in sorted({states[r['id']]['status'] for r in e1 if r['kind']==kind})}
             for kind in ('growth','depth')}
    by_history={str(history):{status:sum(int(r['task']['history'])==history and states[r['id']]['status']==status for r in e1)
                              for status in sorted({states[r['id']]['status'] for r in e1 if int(r['task']['history'])==history})}
                for history in sorted({int(r['task']['history']) for r in e1})}
    return e1,states,dict(revision=frozen,growth_tasks=80,depth_tasks=752,total_tasks=832,
                          status_counts=status_counts,status_counts_by_kind=by_kind,
                          status_counts_by_history=by_history)


def _paired_signflip_p(values,alternative='two-sided'):
    x=np.asarray(values,dtype=float);x=x[np.isfinite(x)]
    n=len(x)
    if n<2:return None
    if alternative not in ('two-sided','greater','less'):raise ValueError('invalid sign-flip alternative')
    mean=float(np.mean(x));observed=abs(mean) if alternative=='two-sided' else mean if alternative=='greater' else -mean
    if n<=20:
        raw=[float(np.mean(x*np.asarray(s))) for s in product((-1.,1.),repeat=n)]
        means=[abs(v) for v in raw] if alternative=='two-sided' else raw if alternative=='greater' else [-v for v in raw]
        return float(sum(v>=observed-1e-14 for v in means)/len(means))
    rng=np.random.default_rng(814)
    signs=rng.choice((-1.,1.),size=(100_000,n))
    simulated=(signs*x).mean(axis=1)
    if alternative=='two-sided':simulated=np.abs(simulated)
    elif alternative=='less':simulated=-simulated
    return float((1+np.sum(simulated>=observed))/(1+len(simulated)))


def _history_lookup(rows):
    result={}
    for row in rows:
        key=(int(row['history']),int(row['root']),row['kernel'])
        if key in result:raise ValueError(f'duplicate E1 history arm {key}')
        result[key]=row
    return result


def build_contrast_vectors(rows, histories=HISTORIES):
    """Return fixed E1 paired contrast columns (history remains row unit)."""
    lookup=_history_lookup(rows)
    names=[]; columns=[]
    def add(name,fn):
        names.append(name);columns.append([fn(h) for h in histories])
    def cell(h,r,k,section,g,key):
        arm=lookup.get((h,r,k))
        if arm is None:return np.nan
        value=arm[section].get(str(g),{}).get(key,np.nan)
        try:return float(value)
        except (TypeError,ValueError):return np.nan
    def subtract(a,b):
        try:return float(a)-float(b)
        except (TypeError,ValueError):return np.nan
    for kernel in BRANCHES:
        add(f'active_root_gap_g7:{kernel}',lambda h: subtract(cell(h,1,kernel,'composition',7,'active_D_share'),cell(h,0,kernel,'composition',7,'active_D_share')))
        add(f'cumulative_root_gap_g7:{kernel}',lambda h: subtract(cell(h,1,kernel,'composition',7,'cumulative_D_fraction'),cell(h,0,kernel,'composition',7,'cumulative_D_fraction')))
        for root in ROOTS:
            add(f'f64_disturbance_reduction_g7:{kernel}:r{root}',
                lambda h: subtract(lookup.get((h,root,kernel),{}).get('f64',{}).get('7',{}).get('base',{}).get('F64'),lookup.get((h,root,kernel),{}).get('f64',{}).get('7',{}).get('10',{}).get('F64')))
    for root in ROOTS:
        for tag in TAGS:
            add(f'f64_candidate_minus_shuffle_{tag}_g7:r{root}',
                lambda h,tag=tag: subtract(lookup.get((h,root,'candidate'),{}).get('f64',{}).get('7',{}).get(tag,{}).get('F64'),lookup.get((h,root,'shuffle'),{}).get('f64',{}).get('7',{}).get(tag,{}).get('F64')))
    for root in ROOTS:
        add(f'f64_shuffle_minus_candidate_10_g7:r{root}',
            lambda h: subtract(lookup.get((h,root,'shuffle'),{}).get('f64',{}).get('7',{}).get('10',{}).get('F64'),lookup.get((h,root,'candidate'),{}).get('f64',{}).get('7',{}).get('10',{}).get('F64')))
    return names,np.asarray(columns,dtype=float).T


def summarize(rows, *, histories=HISTORIES, bootstrap_replicates=10_000, seed=815):
    """Aggregate G1, root composition and F64 with missingness preserved."""
    if len(set(histories))!=len(histories):raise ValueError('history denominator contains duplicates')
    lookup=_history_lookup(rows)
    statuses={}
    exact={}
    for kernel in BRANCHES:
        for root in ROOTS:
            values=[lookup.get((h,root,kernel),{}).get('g1_status','PENDING') for h in histories]
            successes=sum(x=='PASS' for x in values)
            exact[f'{kernel}:r{root}']=dict(successes=successes,trials=len(histories),
                statuses=values,missing=sum(x not in ('PASS','FAIL') for x in values),
                missing_as_failure=True,cp_lower=stats.clopper_pearson_lower(successes,len(histories)))
            statuses[f'{kernel}:r{root}']=dict(Counter(values))
    names,matrix=build_contrast_vectors(rows,histories)
    valid_p={};missing={}
    for i,name in enumerate(names):
        x=matrix[:,i];missing[name]=int((~np.isfinite(x)).sum())
        valid_p[name]=_paired_signflip_p(x)
    exploratory_names=[n for n in names if n not in PRIMARY_DIRECTED]
    exploratory_adjusted=stats.holm_adjust([valid_p[n] if valid_p[n] is not None else 1. for n in exploratory_names]) if exploratory_names else np.asarray([])
    holm={n:float(v) for n,v in zip(exploratory_names,exploratory_adjusted)}
    primary_p={name:_paired_signflip_p(matrix[:,names.index(name)],alternative='greater') for name in PRIMARY_DIRECTED}
    primary_adjusted=stats.holm_adjust([primary_p[n] if primary_p[n] is not None else 1. for n in PRIMARY_DIRECTED])
    primary_holm={n:float(v) for n,v in zip(PRIMARY_DIRECTED,primary_adjusted)}
    # Whole-history rows stay intact; incomplete rows are counted explicitly by
    # the primitive and excluded only from continuous complete-case intervals.
    available=[i for i in range(matrix.shape[1]) if np.isfinite(matrix[:,i]).sum()>=2]
    bootstrap={name:dict(estimate=None,lower=None,upper=None,sample_sd=None,
                         missing_blocks=int((~np.isfinite(matrix[:,i])).sum()),
                         complete_blocks=int(np.isfinite(matrix[:,i]).sum()),status='UNAVAILABLE_INSUFFICIENT_BLOCKS')
               for i,name in enumerate(names)}
    if available:
        reduced=matrix[:,available]
        if np.isfinite(reduced).all(axis=1).sum()>=2:
            result=stats.paired_block_bootstrap(reduced,replicates=bootstrap_replicates,seed=seed)
            for j,i in enumerate(available):
                bootstrap[names[i]]=dict(estimate=float(result.estimate[j]),lower=float(result.lower[j]),upper=float(result.upper[j]),
                    sample_sd=float(np.std(matrix[np.isfinite(matrix[:,i]),i],ddof=1)),
                    missing_blocks=int((~np.isfinite(matrix[:,i])).sum()),complete_blocks=int(np.isfinite(matrix[:,i]).sum()),status='COMPUTED')
    return dict(schema='mgrel05.e1-pilot-review',schema_version=1,
        denominator=dict(histories=list(histories),n=len(histories),branches=list(BRANCHES),roots=list(ROOTS)),
        g1=dict(status_counts=statuses,exact_binomial=exact),
        continuous=dict(contrast_names=exploratory_names,contrasts=bootstrap,missing_by_contrast=missing,
                        p_values={n:valid_p[n] for n in exploratory_names},holm_adjusted=holm,holm_missing_as_p1=True,
                        holm_family='20 fixed legacy E1 exploratory continuous contrast columns jointly',
                        interval_method='whole-history paired max-|t| bootstrap',
                        exploratory_multiple_testing_limit='At n=8 the exact two-sided sign-flip p-value floor is 2/256=0.0078125; Holm adjustment across 20 exploratory columns has minimum attainable value 0.15625. These p-values have coarse resolution and are exploratory; bootstrap intervals are separate summaries and need not agree with a rejection decision.'),
        primary_directed_family=dict(names=list(PRIMARY_DIRECTED),direction='shuffle minus candidate, F64 at 10%, g7; positive is the preregistered direction',
                        legacy_sign_conversion='The legacy candidate-minus-shuffle 10% contrast is retained; primary contrast equals its negative.',
                        contrasts={name:bootstrap[name] for name in PRIMARY_DIRECTED},
                        p_values=primary_p,holm_adjusted=primary_holm,holm_family_size=len(PRIMARY_DIRECTED),
                        exact_signflip='one-sided greater; at n=8 minimum attainable p is 1/256 per contrast'),
        records=rows)


def power_plan(summary, *, target_effects, equivalence_name, equivalence_margin,
               success_probability, success_lower_bound, target_power=.90,
               alpha_family=.05, max_n=4096, simulations=20_000):
    """Legacy single-equivalence planner; not valid for the fixed primary family.

    Confirmation planning must use ``primary_power_plan`` so both H1
    equivalences and all eight G1 branch/root probabilities are included.
    """
    contrasts=summary.get('continuous',{}).get('contrasts') or {}
    expected=summary.get('denominator',{}).get('n')
    incomplete=[]
    if expected!=len(HISTORIES):incomplete.append('history denominator is not the frozen eight')
    for arm,result in summary.get('g1',{}).get('exact_binomial',{}).items():
        if result.get('trials')!=len(HISTORIES) or result.get('missing',len(HISTORIES)):
            incomplete.append(f'G1 {arm} has missing/blocked histories')
    for name,value in contrasts.items():
        if value.get('status')!='COMPUTED' or value.get('missing_blocks')!=0:
            incomplete.append(f'contrast {name} has missing/blocked histories')
    if incomplete:
        return dict(status='POWER_UNAVAILABLE_INCOMPLETE_PILOT',scope='LEGACY_SINGLE_EQUIVALENCE_EXPLORATORY',reasons=incomplete,
                    confirm_n=None,blind_n=None,estimated_family_power=None)
    if not target_effects:raise ValueError('fixed target effects are required')
    missing=[name for name in target_effects if name not in contrasts or contrasts[name].get('sample_sd') is None]
    if missing:raise ValueError(f'pilot variance unavailable for contrasts: {missing}')
    if equivalence_name not in contrasts or contrasts[equivalence_name].get('sample_sd') is None:
        raise ValueError(f'pilot equivalence variance unavailable for {equivalence_name}')
    result=stats.combined_family_power_plan(
        pilot_sd=[contrasts[name]['sample_sd'] for name in target_effects],target_effect=list(target_effects.values()),
        equivalence_sd=contrasts[equivalence_name]['sample_sd'],equivalence_margin=equivalence_margin,equivalence_effect=0.,
        success_probability=success_probability,success_lower_bound=success_lower_bound,
        target_power=target_power,alpha_family=alpha_family,max_n=max_n,simulations=simulations)
    return dict(status='COMPUTED',scope='LEGACY_SINGLE_EQUIVALENCE_EXPLORATORY',
                plan_status=result.status,**{k:v for k,v in result.__dict__.items() if k!='status'})


def primary_power_plan(summary, *, directed_effects, equivalence_margins,
                       g1_success_probabilities, g1_lower_bound,
                       target_power=.90, alpha_family=.05, max_n=4096,
                       simulations=10_000, seed=901):
    """Plan the fixed primary E1 families with a conservative joint-power bound.

    The directed family contains shuffle-minus-candidate F64 reduction at 10%
    for both roots. H1 requires both candidate active and cumulative root gaps
    to satisfy equivalence. G1 requires all eight branch/root CP lower bounds.
    Inputs are fixed design alternatives, never estimated pilot effects.
    """
    expected_directed=set(PRIMARY_DIRECTED);expected_equivalence=set(PRIMARY_EQUIVALENCE)
    expected_g1=set(PRIMARY_G1)
    for label,actual,expected in (
            ('directed_effects',set(directed_effects),expected_directed),
            ('equivalence_margins',set(equivalence_margins),expected_equivalence),
            ('g1_success_probabilities',set(g1_success_probabilities),expected_g1)):
        if actual!=expected:raise ValueError(f'{label} must specify exactly {sorted(expected)}')
    if not (0<target_power<1 and 0<alpha_family<1 and 0<g1_lower_bound<1 and max_n>=32 and simulations>=1000):
        raise ValueError('invalid power planning inputs')
    if any(not np.isfinite(v) or v<=0 for v in directed_effects.values()):
        raise ValueError('directed effects must be finite and positive in shuffle-minus-candidate direction')
    if any(not np.isfinite(v) or v<=0 for v in equivalence_margins.values()):
        raise ValueError('equivalence margins must be finite and positive')
    if any(not np.isfinite(v) or not 0<=v<=1 for v in g1_success_probabilities.values()):
        raise ValueError('G1 probabilities must be in [0,1]')

    incomplete=[]
    if summary.get('denominator',{}).get('n')!=len(HISTORIES):incomplete.append('pilot history denominator is not frozen n=8')
    exact=summary.get('g1',{}).get('exact_binomial',{})
    for arm in sorted(expected_g1):
        row=exact.get(arm,{})
        if row.get('trials')!=len(HISTORIES) or row.get('missing',len(HISTORIES))!=0:
            incomplete.append(f'G1 {arm} has missing/blocked histories')
    contrasts=summary.get('continuous',{}).get('contrasts',{})
    required=expected_directed|expected_equivalence
    for name in sorted(required):
        value=contrasts.get(name,{})
        if value.get('status')!='COMPUTED' or value.get('complete_blocks')!=len(HISTORIES) or value.get('missing_blocks')!=0:
            incomplete.append(f'contrast {name} has missing/blocked histories')
        if value.get('sample_sd') is None or not np.isfinite(value.get('sample_sd',np.nan)) or value.get('sample_sd',0)<=0:
            incomplete.append(f'contrast {name} lacks positive finite pilot variance')
    if incomplete:
        return dict(status='POWER_UNAVAILABLE_INCOMPLETE_PILOT',reasons=incomplete,
                    confirm_n=None,blind_n=None,estimated_family_power=None,
                    fixed_primary_families=dict(directed=list(PRIMARY_DIRECTED),
                        equivalence=list(PRIMARY_EQUIVALENCE),g1=list(PRIMARY_G1)))

    family_size=len(expected_directed)+len(expected_equivalence)+len(expected_g1)
    alpha_cell=alpha_family/family_size
    chosen=None;power_components={};family_lower=0.
    for n in range(32,max_n+1):
        directed={}
        critical=norm.ppf(1-alpha_cell)
        for i,name in enumerate(PRIMARY_DIRECTED):
            sd=float(contrasts[name]['sample_sd']);effect=float(directed_effects[name])
            directed[name]=float(norm.sf(critical-effect*np.sqrt(n)/sd))
        equivalence={}
        for i,name in enumerate(PRIMARY_EQUIVALENCE):
            equivalence[name]=stats.equivalence_power(n=n,sd=float(contrasts[name]['sample_sd']),
                margin=float(equivalence_margins[name]),true_effect=0.,alpha_family=alpha_cell,
                family_size=1,simulations=simulations,seed=seed+n+i)
        g1={name:stats.exact_binomial_success_power(n=n,success_probability=float(g1_success_probabilities[name]),
                target_lower_bound=g1_lower_bound,alpha=alpha_cell) for name in PRIMARY_G1}
        components={**{f'directed:{k}':v for k,v in directed.items()},
                    **{f'equivalence:{k}':v for k,v in equivalence.items()},
                    **{f'g1:{k}':v for k,v in g1.items()}}
        # Union bound: this lower bound needs no independence assumptions.
        family_lower=max(0.,1.-sum(1.-v for v in components.values()))
        power_components=components
        if family_lower>=target_power:chosen=n;break
    if chosen is None:chosen=max_n
    return dict(status='COMPUTED',plan_status='TARGET_REACHED' if family_lower>=target_power else 'TARGET_NOT_REACHED_WITHIN_MAX_N',
                confirm_n=chosen,blind_n=max(32,chosen),estimated_family_power=family_lower,
                component_power=power_components,per_test_alpha=alpha_cell,family_size=family_size,
                joint_bound='Bonferroni alpha allocation plus union-bound family power; no independence assumption',
                target_power=target_power,alpha_family=alpha_family,
                directed_effects=dict(directed_effects),equivalence_margins=dict(equivalence_margins),
                g1_success_probabilities=dict(g1_success_probabilities),g1_lower_bound=g1_lower_bound,
                confirm_floor=32,blind_floor=32)


def _json_default(value):
    """Convert NumPy scalars emitted by numerical gates into JSON values."""
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,Path):return str(value)
    raise TypeError(f'not JSON serializable: {type(value).__name__}')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data-root',type=Path,required=True)
    p.add_argument('--release-manifest',type=Path,required=True)
    p.add_argument('--revision',help='optional exact frozen code hash; otherwise taken from release manifest')
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--bootstrap-replicates',type=int,default=10_000)
    a=p.parse_args()
    e1,states,authorization=authorize_e1(a.data_root,a.release_manifest,a.revision)
    rows=[]
    for history in HISTORIES:rows.extend(collect_history(a.data_root,history,states))
    report=summarize(rows,bootstrap_replicates=a.bootstrap_replicates)
    report['authorization']=authorization
    report['power']={'status':'POWER_UNAVAILABLE_INCOMPLETE_PILOT',
                     'confirm_n':None,'blind_n':None,'estimated_family_power':None}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False,default=_json_default)+'\n')
    print(json.dumps(dict(output=str(a.output),histories=len(HISTORIES),coverage=authorization,g1=report['g1']['exact_binomial'],
                          contrast_columns=len(report['continuous']['contrast_names'])),indent=2))


if __name__=='__main__':main()
