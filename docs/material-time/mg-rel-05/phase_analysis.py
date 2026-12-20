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
    """Summarize paired histories separately within every declared condition."""
    by={}; missing=[]
    for r in records:
        share=r.get('active_D_share')
        if share is None:
            missing.append(dict(history=r.get('history'),root=r.get('root'),generation=r.get('generation'),status='BLOCKED_ACTIVE_SHARE_MISSING'))
            continue
        cond=tuple((k,r.get(k)) for k in ('q','a','b','kernel','grammar','schedule','initial_graph'))
        key=(cond,r['history'],r['generation'])
        by.setdefault(key,{})[int(r['root'])]=float(share)
    rows=[]
    for (cond,h,g),roots in sorted(by.items(),key=lambda z:(str(z[0][0]),z[0][1],z[0][2])):
        rows.append(dict(condition=dict(cond),history=h,generation=g,root_x={str(k):v for k,v in sorted(roots.items())},
                         root_m={str(k):float(order_parameter(v)) for k,v in sorted(roots.items())},
                         root_gap=(float(order_parameter(roots[0])-order_parameter(roots[1])) if set(roots)=={0,1} else None),
                         tag_correlation=dict(status='BLOCKED',reason='stored growth records contain aggregate D_count only; edge-level tags are not persisted')))
    groups={}
    for (cond,h,g),roots in by.items(): groups.setdefault((cond,g),[]).append((h,roots))
    summaries=[]
    for (cond,g),histories in sorted(groups.items(),key=lambda z:(str(z[0][0]),z[0][1])):
        means=np.array([np.mean([order_parameter(x) for x in roots.values()]) for _,roots in histories if roots])
        gaps=np.array([order_parameter(r[0])-order_parameter(r[1]) for _,r in histories if set(r)=={0,1}])
        summaries.append(dict(condition=dict(cond),generation=g,n_histories=int(len(means)),
            mean_order_parameter=float(means.mean()) if len(means) else None,
            variance_history_means=float(np.var(means,ddof=1)) if len(means)>1 else None,binder=binder(means),
            paired_root_gap=dict(n=int(len(gaps)),mean=float(gaps.mean()) if len(gaps) else None,values=gaps.tolist())))
    out=dict(histories=rows,groups=summaries,missing=missing,grouping='condition × generation; histories are independent blocks')
    return out


def finite_size_fit(sizes,values,holdout_index=None, powers=(.25,.5,1.0)):
    """Fixed-window competing correction fits with normalized holdout indexing."""
    x=np.asarray(sizes,float);y=np.asarray(values,float)
    if len(x)!=len(y) or len(x)<4 or np.any(x<=0):return dict(status='UNRESOLVED',reason='need >=4 paired positive sizes')
    holdout_index=len(x)-1 if holdout_index is None else int(holdout_index)%len(x)
    tr=np.arange(len(x))!=holdout_index; models=[]
    for beta in powers:
        xx=x[tr]**(-float(beta)); yy=y[tr]; coef=np.polyfit(xx,yy,1)
        pred=float(np.polyval(coef,x[holdout_index]**(-float(beta))))
        models.append(dict(model=f'y_inf + c/N^{beta:g}',beta=float(beta),training_indices=np.flatnonzero(tr).tolist(),
            holdout_index=holdout_index,asymptote=float(coef[1]),correction=float(coef[0]),prediction=pred,
            observed=float(y[holdout_index]),holdout_error=float(y[holdout_index]-pred),
            training_rmse=float(np.sqrt(np.mean((np.polyval(coef,xx)-yy)**2)))))
    return dict(status='COMPUTED',holdout_index=holdout_index,models=models)


def cross_grammar(training, target):
    """Compare already globally normalized curves on their common x grid."""
    a=np.asarray(training,float);b=np.asarray(target,float)
    if a.shape!=b.shape or a.ndim!=1 or not len(a):return dict(status='UNRESOLVED',reason='no common normalized curve grid')
    rel=float(np.sqrt(np.mean((a-b)**2))/max(np.sqrt(np.mean(a*a)),1e-15))
    return dict(status='DESCRIPTIVE_WITHIN_MARGIN' if rel<=.10 else 'DESCRIPTIVE_OUTSIDE_MARGIN',relative_rmse=rel,margin=.10,points=len(a),
        uncertainty='not computed here; requires whole-history simultaneous interval before equivalence inference')


def densification_edges(q_values,epsilon_values,gaps,benefits,limit=2):
    """Frozen adjacent-edge ranking; ties break lexicographically on grid indices."""
    q=np.asarray(q_values,float); e=np.asarray(epsilon_values,float)
    g=np.asarray(gaps,float); b=np.asarray(benefits,float)
    if g.shape!=(len(q),len(e)) or b.shape!=g.shape: raise ValueError('grid shape mismatch')
    candidates=[]
    for i in range(len(q)):
        for j in range(len(e)):
            for di,dj in ((1,0),(0,1)):
                ii,jj=i+di,j+dj
                if ii>=len(q) or jj>=len(e): continue
                score=float(np.median(np.abs([g[ii,jj]-g[i,j],(b[ii,jj]-b[i,j])/.10])))
                candidates.append((score,(i,j),(ii,jj)))
    candidates.sort(key=lambda x:(-x[0],x[1],x[2]))
    return [dict(score=s,edge=[list(a),list(z)],endpoints=[[float(q[a[0]]),float(e[a[1]])],[float(q[z[0]]),float(e[z[1]])]]) for s,a,z in candidates[:int(limit)]]


def summarize_growth_metadata(records):
    """E4 edge-tag correlation from growth-only v1 metadata; never schedules probes."""
    import scaling
    grouped={};blocked=[]
    for r in records:
        meta=r.get('metadata') or {}; arrays=r.get('arrays')
        cond=tuple((k,r.get(k)) for k in ('q','a','b','kernel','grammar','schedule','initial_graph'))
        if meta.get('metadata_status')!='COMPLETE' or arrays is None or 'tags' not in arrays:
            blocked.append(dict(condition=dict(cond),generation=r.get('generation'),status='BLOCKED_METADATA'))
            continue
        key=(cond,int(r['generation'])); sample=scaling._tag_geometry_correlation(int(meta['n']),arrays['edges'],arrays['tags'],
            seed=int(r.get('history',0))+int(r.get('root',0))*1009+int(r['generation']))
        grouped.setdefault(key,[]).append(sample)
    summaries=[]
    for (cond,generation),samples in sorted(grouped.items(),key=lambda z:(str(z[0][0]),z[0][1])):
        valid=[x for x in samples if x['status']=='COMPUTED']
        summaries.append(dict(condition=dict(cond),generation=generation,n_histories=len(samples),
            n_computed=len(valid),mean_correlation_length=float(np.mean([x['length'] for x in valid if x['length'] is not None])) if any(x['length'] is not None for x in valid) else None,
            length_statuses=[x['length_status'] for x in samples],fit_status='COMPUTED' if valid else 'UNRESOLVED',
            individual=samples))
    return dict(groups=summaries,blocked=blocked,source='growth-only verified edge tags; no additional probe tasks')


def compare_phase_models(q_values,sizes,root_gaps,holdout_size=-1):
    """Result-blind descriptive alternatives with one whole-size holdout.

    Reports held-out predictions for analytic root-memory product, continuous
    finite-size scaling, smooth crossover, and pure exponential memory decay.
    These point-error diagnostics are not equivalence tests; D owns simultaneous
    uncertainty and family-adjusted decisions.
    """
    from scipy.optimize import curve_fit
    q=np.asarray(q_values,float); n=np.asarray(sizes,float); y=np.asarray(root_gaps,float)
    if y.shape!=(len(n),len(q)) or len(n)<4 or len(q)<4 or np.any(n<=0):
        return dict(status='UNRESOLVED',reason='need >=4 sizes and >=4 q values in a size × q matrix')
    h=int(holdout_size)%len(n); tr=np.arange(len(n))!=h; models=[]
    def add(name,predictor,params):
        pred_train=np.asarray(predictor(n[tr,None],q[None,:],*params)); pred_hold=np.asarray(predictor(n[h],q,*params))
        models.append(dict(model=name,parameters=[float(v) for v in params],training_rmse=float(np.sqrt(np.mean((pred_train-y[tr])**2))),
            holdout_rmse=float(np.sqrt(np.mean((pred_hold-y[h])**2))),holdout_prediction=pred_hold.tolist(),holdout_observed=y[h].tolist(),
            status='DESCRIPTIVE_POINT_ERROR_ONLY'))
    try:
        # Analytic product of repeated root-memory factors: |2q−1|^g.
        qq=np.broadcast_to(q,(int(tr.sum()),len(q))); target=y[tr].ravel(); base=np.abs(2*qq.ravel()-1)
        def mem(b,a,p): return a*np.power(np.maximum(b,1e-8),p)
        par,_=curve_fit(mem,base,target,p0=(1.,1.),bounds=([0.,0.],[10.,100.]),maxfev=20000)
        add('analytic_root_memory_product',lambda ns,qs,a,p:a*np.maximum(np.abs(2*qs-1),1e-8)**p,par)
    except Exception as exc: models.append(dict(model='analytic_root_memory_product',status='UNRESOLVED',reason=str(exc)))
    try:
        # Smooth q crossover with size-dependent amplitude correction.
        Q=np.broadcast_to(q,(int(tr.sum()),len(q))).ravel(); N=np.broadcast_to(n[tr,None],(int(tr.sum()),len(q))).ravel(); target=y[tr].ravel()
        def smooth(z,lo,hi,qc,width,c):
            qx,nx=z;return lo+(hi-lo)/(1+np.exp(np.clip(-(qx-qc)/width,-40,40)))+c/nx
        par,_=curve_fit(smooth,(Q,N),target,p0=(float(target.min()),float(target.max()),.5,.1,0.),maxfev=30000)
        add('smooth_crossover',lambda ns,qs,*p:smooth((np.broadcast_to(qs,np.shape(ns*qs)),np.broadcast_to(ns,np.shape(ns*qs))),*p),par)
    except Exception as exc: models.append(dict(model='smooth_crossover',status='UNRESOLVED',reason=str(exc)))
    try:
        Q=np.broadcast_to(q,(int(tr.sum()),len(q))).ravel(); N=np.broadcast_to(n[tr,None],(int(tr.sum()),len(q))).ravel(); target=y[tr].ravel()
        def fss(z,a,b,qc,nu,beta):
            qx,nx=z;return a+b*np.sign(qx-qc)*np.power(np.abs(qx-qc)*np.power(nx,1/nu)+1e-8,beta)
        par,_=curve_fit(fss,(Q,N),target,p0=(0.,.1,.5,1.,1.),bounds=([-10,-10,0,.1,.1],[10,10,1,10,5]),maxfev=50000)
        add('continuous_transition_finite_size_scaling',lambda ns,qs,*p:fss((np.broadcast_to(qs,np.shape(ns*qs)),np.broadcast_to(ns,np.shape(ns*qs))),*p),par)
    except Exception as exc: models.append(dict(model='continuous_transition_finite_size_scaling',status='UNRESOLVED',reason=str(exc)))
    try:
        target=y[tr].ravel(); N=np.broadcast_to(n[tr,None],(int(tr.sum()),len(q))).ravel(); Q=np.broadcast_to(q,(int(tr.sum()),len(q))).ravel()
        def decay(z,a,l,intercept):
            nx,qx=z;return intercept+a*np.exp(-l*nx)+0*qx
        par,_=curve_fit(decay,(N,Q),target,p0=(1.,.01,0.),bounds=([-10,0,-10],[10,100,10]),maxfev=20000)
        add('pure_exponential_memory_decay',lambda ns,qs,*p:p[2]+p[0]*np.exp(-p[1]*ns)+0*qs,par)
    except Exception as exc: models.append(dict(model='pure_exponential_memory_decay',status='UNRESOLVED',reason=str(exc)))
    return dict(status='COMPUTED',holdout_size=float(n[h]),holdout_index=h,training_size_indices=np.flatnonzero(tr).tolist(),models=models,
        interpretation='descriptive point-error model comparison; held-out prediction only, not equivalence or class promotion')


def load_growth(task,g):
    p=runner.growth_row_path(task,g)
    if not p.exists():return None
    row=json.loads(p.read_text())
    local=row.get('local',{})
    share=local.get('active_D_share')
    count=local.get('active_D_count')
    return dict(history=task.history,root=task.root,generation=g,q=task.q,a=task.a,b=task.b,
                kernel=task.kernel,grammar=task.grammar,
                active_D_share=share,D_count=count,
                status='COMPUTED' if share is not None else 'BLOCKED_ACTIVE_SHARE_MISSING')


def audit_plan(rows):
    e4=[r for r in rows if 'E4' in r.get('experiments',[]) and r['kind']=='growth']
    e5=[r for r in rows if 'E5' in r.get('experiments',[])]
    return dict(e4_growth_rows=len(e4),e4_generations=sorted(set(r['gmax'] for r in e4)),
      e4_kernels=sorted(set(r['task']['kernel'] for r in e4)),e4_has_per_grid_depth=any(r['kind']=='depth' for r in rows if 'E4' in r.get('experiments',[])),
      e4_has_f64_disturbance=all(r.get('metrics')=='cheap' for r in e4),
      e5_grammars=sorted(set(r['task']['grammar'] for r in e5)),e5_has_blind_gate=False,
      e5_has_schedule_tasks=any('schedule' in json.dumps(r).lower() for r in e5),e5_has_initial_graph_tasks=any('initial_graph' in json.dumps(r).lower() for r in e5),
      e5_generation_probe_levels=sorted(set(r.get('generation') for r in e5 if r['kind']=='probe')))
