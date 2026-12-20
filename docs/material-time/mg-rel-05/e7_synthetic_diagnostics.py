"""Analysis-only E7 numerical diagnostics on caller-supplied synthetic graphs."""
from __future__ import annotations

import numpy as np

import scaling


def _laplacian(n,edges):
    return scaling._laplacian(int(n),np.asarray(edges,dtype=np.int64)).toarray()


def exact_wave(n,edges,initial_field,initial_velocity,kappa,time):
    """Exact small-graph solution for u''=-kappa L u via dense eigendecomposition."""
    L=_laplacian(n,edges);values,vectors=np.linalg.eigh(L)
    x0=np.asarray(initial_field,float);v0=np.asarray(initial_velocity,float)
    if x0.shape!=(n,) or v0.shape!=(n,):raise ValueError('initial fields must match graph size')
    omega=np.sqrt(np.maximum(0.,float(kappa)*values));qx=vectors.T@x0;qv=vectors.T@v0
    c=np.cos(omega*float(time));s=np.ones_like(omega)
    nonzero=omega>1e-14;s[nonzero]=np.sin(omega[nonzero]*float(time))/omega[nonzero]
    x=vectors@(c*qx+s*qv)
    v=vectors@(-omega*np.sin(omega*float(time))*qx+c*qv)
    return x,v


def leapfrog_trace(n,edges,initial_field,initial_velocity,*,kappa,dt,max_time):
    """Reproduce the deployed recurrence and expose synchronized velocities.

    `half_velocity[k]` is (u[k+1]-u[k])/dt. Integer-time velocity at k>=1 is
    centered from adjacent half steps. The discrete invariant is evaluated at
    each half step as ||v[k+1/2]||² + kappa*u[k+1]^T L u[k].
    """
    if dt<=0 or max_time<=0:raise ValueError('dt and max_time must be positive')
    L=_laplacian(n,edges);x0=np.asarray(initial_field,float);v0=np.asarray(initial_velocity,float)
    if x0.shape!=(n,) or v0.shape!=(n,):raise ValueError('initial fields must match graph size')
    count=int(round(max_time/dt))
    if not np.isclose(count*dt,max_time,rtol=0,atol=1e-12):raise ValueError('max_time must lie on the dt grid')
    xs=[x0.copy()]
    x=x0+dt*v0-.5*float(kappa)*dt*dt*(L@x0)
    xs.append(x.copy())
    for step in range(1,count+1):
        xnext=2*x-xs[-2]-float(kappa)*dt*dt*(L@x)
        xs.append(xnext.copy());x=xnext
    xs=np.asarray(xs)
    half=(xs[1:]-xs[:-1])/dt
    invariant=np.asarray([float(v@v+float(kappa)*(xs[i+1]@(L@xs[i])))
                          for i,v in enumerate(half)])
    synchronized=[];sync_energy=[]
    for i in range(1,len(xs)-1):
        velocity=(xs[i+1]-xs[i-1])/(2*dt)
        synchronized.append(velocity)
        sync_energy.append(float(velocity@velocity+float(kappa)*(xs[i]@(L@xs[i]))))
    return dict(times=np.arange(len(xs))*dt,fields=xs,half_step_velocities=half,
                discrete_invariant=invariant,synchronized_times=np.arange(1,len(xs)-1)*dt,
                synchronized_velocities=np.asarray(synchronized),synchronized_energy=np.asarray(sync_energy),
                dt=float(dt),kappa=float(kappa),max_time=float(max_time))


def wave_front_tail(times,fields,source,thresholds):
    """Graph-distance front radii, field-energy tails, and interval-censored arrivals."""
    times=np.asarray(times,float);fields=np.asarray(fields,float)
    if fields.ndim!=2 or len(fields)!=len(times) or np.any(np.diff(times)<=0):
        raise ValueError('fields must be increasing time × vertex values')
    n=fields.shape[1]
    if source<0 or source>=n:raise ValueError('source is outside the graph')
    # This helper reports threshold times; graph-aware radii are added below.
    output={}
    for threshold in thresholds:
        threshold=float(threshold);hit=np.abs(fields)>=threshold
        vertex_rows=[]
        for vertex in range(n):
            where=np.flatnonzero(hit[:,vertex])
            if len(where):
                i=int(where[0]);lo=times[i] if i==0 else times[i-1]
                vertex_rows.append(dict(vertex=vertex,status='DETECTED',lower_time=float(lo),upper_time=float(times[i])))
            else:
                vertex_rows.append(dict(vertex=vertex,status='RIGHT_CENSORED',lower_time=float(times[-1]),upper_time=None))
        output[str(threshold)]=dict(threshold=threshold,detected=sum(r['status']=='DETECTED' for r in vertex_rows),
            censored=sum(r['status']=='RIGHT_CENSORED' for r in vertex_rows),vertex_arrivals=vertex_rows,
            interval_censoring='first detection lies in (previous_sample_time, detection_time]; no hit is right-censored at final time')
    return output


def graph_front_tail(times,fields,edges,source,thresholds):
    """Add shortest-path front radius and squared-amplitude tail fractions."""
    times=np.asarray(times,float);fields=np.asarray(fields,float);adj=scaling._adjacency(fields.shape[1],edges)
    dist=scaling._distances(adj,int(source));arrival=wave_front_tail(times,fields,source,thresholds)
    for key,row in arrival.items():
        threshold=row['threshold'];front=[];tails=[]
        for field in fields:
            active=np.abs(field)>=threshold
            front.append(None if not np.any(active) else int(np.max(dist[active])))
            e=np.square(field);total=float(e.sum())
            tails.append(None if total<=0 else float(e[np.abs(field)<threshold].sum()/total))
        row['shortest_path_front_radius']=front
        row['squared_amplitude_tail_fraction']=tails
        row['distance_measure']='unweighted shortest-path distance from this source vertex'
    return arrival


def fit_front_slope(times,radii,*,minimum_points=4):
    """Fit log radius versus log time on every positive finite supplied point."""
    t=np.asarray(times,float);r=np.asarray(radii,dtype=object)
    values=np.asarray([np.nan if x is None else float(x) for x in r],float)
    mask=np.isfinite(t)&np.isfinite(values)&(t>0)&(values>0)
    if int(mask.sum())<minimum_points:
        return dict(status='UNRESOLVED',points=int(mask.sum()),minimum_points=int(minimum_points),exponent=None)
    coef=np.polyfit(np.log(t[mask]),np.log(values[mask]),1)
    residual=np.log(values[mask])-np.polyval(coef,np.log(t[mask]))
    return dict(status='ESTIMATED',points=int(mask.sum()),minimum_points=int(minimum_points),
                exponent=float(coef[0]),log_rmse=float(np.sqrt(np.mean(residual**2))),
                window=t[mask].tolist(),models=dict(ballistic=1.,diffusive=.5,free='unconstrained'))


def source_selection_comparison(n,edges,*,max_sources=32,seed=910):
    """Compare current linspace/first-source choice with exact and seeded ranks.

    Intended only for small synthetic graphs (N<=512), where the all-vertex
    mean-distance reference can be calculated without campaign resource risk.
    """
    if n>512:raise ValueError('exact source comparison limited to N<=512')
    adj=scaling._adjacency(n,edges)
    sample=np.unique(np.linspace(0,n-1,min(n,max_sources),dtype=int))
    all_dist=np.asarray([scaling._distances(adj,i) for i in range(n)],dtype=float)
    exact_score=all_dist.mean(axis=1)
    current_score=all_dist[:,sample].mean(axis=1)
    seeded=np.sort(np.random.default_rng(seed).choice(n,size=min(n,max_sources),replace=False))
    seeded_score=all_dist[:,seeded].mean(axis=1)
    def summary(scores,selected):
        order=np.argsort(scores,kind='stable')
        return dict(central=int(order[0]),peripheral=int(order[-1]),
                    central_exact_mean_distance=float(exact_score[order[0]]),
                    peripheral_exact_mean_distance=float(exact_score[order[-1]]),
                    selected_exact_rank_error=dict(central=float(exact_score[order[0]]-exact_score.min()),
                                                   peripheral=float(exact_score.max()-exact_score[order[-1]])),
                    score_sample=list(map(int,selected)))
    current=summary(current_score,sample)
    exact=summary(exact_score,np.arange(n))
    alternative=summary(seeded_score,seeded)
    return dict(n=int(n),method='all-pairs BFS on synthetic control',
        current_linspace=dict(sample=list(map(int,sample)),uniform_source=int(sample[0]),**current),
        seeded_sample=dict(seed=int(seed),sample=list(map(int,seeded)),**alternative),
        exact_all_vertex=exact,
        uniform_semantics='Current propagation field is a delta source at the first linspace sample; it is not the average over the uniform source distribution.')
