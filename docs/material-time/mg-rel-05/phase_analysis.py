"""Result-blind E4 phase and E5 cross-grammar summaries for MG5 records."""
from pathlib import Path
import json
import numpy as np
import runner
import mechanisms as m


def order_parameter(x): return 2.0*np.asarray(x,dtype=float)-1.0


def binder(values):
    z=np.asarray(values,dtype=float); second=float(np.mean(z**2)); fourth=float(np.mean(z**4))
    if not np.isfinite(second) or second==0:
        return dict(value=None,status='UNRESOLVED',reason='zero or invalid second moment',second_moment=second,fourth_moment=fourth)
    return dict(value=float(1-fourth/(3*second**2)),status='COMPUTED',second_moment=second,fourth_moment=fourth)


def summarize_histories(records):
    """Records contain history, root, generation, D_count, n_edges and optional tags."""
    by={}
    for r in records:
        x=float(r['D_count'])/float(r['n_edges']); by.setdefault((r['history'],r['generation']),{})[int(r['root'])]=x
    rows=[]
    for (h,g),roots in sorted(by.items()):
        rows.append(dict(history=h,generation=g,root_x={str(k):v for k,v in sorted(roots.items())},
                         root_m={str(k):float(order_parameter(v)) for k,v in sorted(roots.items())},
                         root_gap=(float(order_parameter(roots[0])-order_parameter(roots[1])) if set(roots)=={0,1} else None),
                         tag_correlation=dict(status='BLOCKED',reason='stored growth records contain aggregate D_count only; edge-level tags are not persisted')))
    means=np.array([np.mean([order_parameter(x) for x in roots.values()]) for roots in by.values() if roots])
    out=dict(histories=rows,mean_order_parameter=float(means.mean()) if len(means) else None,
             variance_history_means=float(np.var(means,ddof=1)) if len(means)>1 else None,binder=binder(means))
    gaps=np.array([r['root_gap'] for r in rows if r['root_gap'] is not None])
    out['paired_root_gap']=dict(n=int(len(gaps)),mean=float(gaps.mean()) if len(gaps) else None,values=gaps.tolist())
    return out


def finite_size_fit(sizes,values,holdout_index=-1):
    """Linear correction in 1/N, trained excluding last point by default."""
    x=np.asarray(sizes,float);y=np.asarray(values,float)
    if len(x)!=len(y) or len(x)<4 or np.any(x<=0):return dict(status='UNRESOLVED',reason='need >=4 paired positive sizes')
    tr=np.arange(len(x))!=holdout_index; xx=1/x[tr]; yy=y[tr]
    coef=np.polyfit(xx,yy,1); pred=float(np.polyval(coef,1/x[holdout_index])); err=float(y[holdout_index]-pred)
    return dict(status='COMPUTED',model='y_inf + c/N',training_indices=np.flatnonzero(tr).tolist(),holdout_index=int(holdout_index),asymptote=float(coef[1]),correction=float(coef[0]),prediction=pred,observed=float(y[holdout_index]),holdout_error=err,training_rmse=float(np.sqrt(np.mean((np.polyval(coef,xx)-yy)**2))))


def cross_grammar(training, target):
    """Compare already globally normalized curves on their common x grid."""
    a=np.asarray(training,float);b=np.asarray(target,float)
    if a.shape!=b.shape or a.ndim!=1 or not len(a):return dict(status='UNRESOLVED',reason='no common normalized curve grid')
    rel=float(np.sqrt(np.mean((a-b)**2))/max(np.sqrt(np.mean(a*a)),1e-15))
    return dict(status='SUPPORTED' if rel<=.10 else 'REJECTED',relative_rmse=rel,margin=.10,points=len(a))


def load_growth(task,g):
    p=runner.growth_row_path(task,g)
    if not p.exists():return None
    row=json.loads(p.read_text())
    return dict(history=task.history,root=task.root,generation=g,D_count=row['D_count'],n_edges=5*row['n']-5)


def audit_plan(rows):
    e4=[r for r in rows if 'E4' in r.get('experiments',[]) and r['kind']=='growth']
    e5=[r for r in rows if 'E5' in r.get('experiments',[])]
    return dict(e4_growth_rows=len(e4),e4_generations=sorted(set(r['gmax'] for r in e4)),
      e4_kernels=sorted(set(r['task']['kernel'] for r in e4)),e4_has_per_grid_depth=any(r['kind']=='depth' for r in rows if 'E4' in r.get('experiments',[])),
      e4_has_f64_disturbance=all(r.get('metrics')=='cheap' for r in e4),
      e5_grammars=sorted(set(r['task']['grammar'] for r in e5)),e5_has_blind_gate=False,
      e5_has_schedule_tasks=any('schedule' in json.dumps(r).lower() for r in e5),e5_has_initial_graph_tasks=any('initial_graph' in json.dumps(r).lower() for r in e5),
      e5_generation_probe_levels=sorted(set(r.get('generation') for r in e5 if r['kind']=='probe')))
