"""Scratch D01-R1 fixed graph propagation; no campaign integration."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse.linalg import expm_multiply

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import scaling

NAMESPACE=0x4e303152
QUANTILES=tuple(scaling.QUANTILES)
THRESHOLDS=tuple(scaling.THRESHOLDS)


def uniform_vertex(n, seed_words):
    words=tuple(seed_words)
    if n<1 or not words or any(not isinstance(w,(int,np.integer)) or w<0 for w in words):
        raise ValueError("valid graph size and nonnegative seed words required")
    return int(np.random.default_rng([NAMESPACE,*map(int,words),0]).integers(n))


def probability(field,degree,expected_mass):
    field=np.asarray(field,float)
    degree=np.asarray(degree,float)
    if field.shape!=degree.shape or np.any(degree<=0) or not np.isfinite(degree).all():
        raise ValueError("invalid degree vector")
    if not np.isfinite(field).all() or not np.isfinite(expected_mass) or expected_mass<=0:
        raise ValueError("invalid heat field or mass")
    raw=np.sqrt(degree)*field
    actual=float(raw.sum())
    negative=float(-raw[raw<0].sum())
    if abs(actual/expected_mass-1)>1e-10:
        raise ValueError("heat mass discrepancy")
    if negative/expected_mass>1e-12:
        raise ValueError("negative heat probability mass")
    weights=raw.clip(min=0)
    weights/=weights.sum()
    return weights,dict(raw_mass=actual,expected_mass=float(expected_mass),
                        relative_mass_error=abs(actual/expected_mass-1),
                        clipped_negative_mass=negative)


class SpatialSummary:
    def __init__(self,adj,source):
        self.distance=scaling._distances(adj,source)
        self.order=np.argsort(self.distance,kind="stable")

    def radii(self,weights):
        total=float(weights.sum())
        if total<=0:
            return {str(q):None for q in QUANTILES}
        cumulative=np.cumsum(weights[self.order])/total
        indices=np.minimum(np.searchsorted(cumulative,QUANTILES),len(cumulative)-1)
        return {str(q):int(self.distance[self.order[i]]) for q,i in zip(QUANTILES,indices)}

    def summary(self,values,weights):
        total=float(weights.sum())
        hits={str(t):np.abs(values)>=t for t in THRESHOLDS}
        return dict(quantile_radius=self.radii(weights),
                    threshold_radius={t:int(self.distance[hit].max()) if hit.any() else None
                                      for t,hit in hits.items()},
                    tail_fraction={t:float(weights[~hit].sum()/total) if total>0 else None
                                   for t,hit in hits.items()})


def arrivals(times,fields,thresholds=THRESHOLDS):
    """First *sampled* detections, compact histogram with t=0 and censor counts."""
    times=np.asarray(times,float)
    fields=np.asarray(fields,float)
    if fields.ndim!=2 or len(times)!=len(fields) or times[0]!=0 or np.any(np.diff(times)<=0):
        raise ValueError("expected strictly increasing grid including time zero")
    if not np.isfinite(fields).all():
        raise ValueError("nonfinite arrival field")
    rows=[]
    for threshold in thresholds:
        hit=np.abs(fields)>=threshold
        ever=hit.any(axis=0)
        first=np.argmax(hit[:,ever],axis=0)
        counts=np.bincount(first,minlength=len(times))
        intervals=[dict(lower_time=float(0 if i==0 else times[i-1]),
                        upper_time=float(t),count=int(counts[i]))
                   for i,t in enumerate(times)]
        rows.append(dict(threshold=float(threshold),detected=int(ever.sum()),
                         censored=int((~ever).sum()),right_censor_time=float(times[-1]),
                         intervals=intervals,
                         arrival_quantiles={str(q):float(np.quantile(times[first],q)) if ever.any() else None
                                            for q in QUANTILES}))
    return rows


def validated_graph(n,edges):
    edges=np.asarray(edges,dtype=int)
    if n<2 or edges.ndim!=2 or edges.shape[1]!=2 or not len(edges):
        raise ValueError("invalid graph")
    if edges.min()<0 or edges.max()>=n or np.any(edges[:,0]==edges[:,1]):
        raise ValueError("invalid edges")
    if len(np.unique(np.sort(edges,axis=1),axis=0))!=len(edges):
        raise ValueError("duplicate edges")
    adj=scaling._adjacency(n,edges)
    degree=np.array([len(row) for row in adj],float)
    if np.any(degree<=0):
        raise ValueError("isolated vertex")
    scaling._distances(adj,0)
    return edges,adj,degree,scaling._laplacian(n,edges)


def energy_density(edges,degree,field,velocity,kappa):
    u,v=edges.T
    scaled=field/np.sqrt(degree)
    contributions=.5*kappa*(scaled[u]-scaled[v])**2
    density=velocity**2
    np.add.at(density,u,contributions)
    np.add.at(density,v,contributions)
    return density


def grid(times,kappas,dts):
    t=np.asarray(times,float)
    if t.ndim!=1 or not len(t) or t[0]<=0 or np.any(np.diff(t)<=0) or not np.isfinite(t).all():
        raise ValueError("positive times must be increasing")
    if not kappas or not dts or any(not np.isfinite(s) or s<=0 for s in (*kappas,*dts)):
        raise ValueError("positive kappa and dt required")
    for dt in dts:
        if np.max(abs(t/dt-np.rint(t/dt)))>1e-9:
            raise ValueError("wave times must be integral steps")
        if max(kappas)*dt*dt*2>=4:
            raise ValueError("leapfrog stability bound violated")
    return np.r_[0.,t]


def propagate(n,edges,seed_words,*,times=(.25,.5,1.,2.),kappas=tuple(scaling.KAPPAS),
              dts=tuple(scaling.DT_STEPS),source_override=None,capture=False):
    """Return versioned corrected observations from the same recurrence."""
    times=grid(times,kappas,dts)
    edges,adj,degree,lap=validated_graph(n,edges)
    native,rank=scaling._source_vectors(n,edges)
    indices={key:int(vec.argmax()) for key,vec in native.items()}
    uniform=uniform_vertex(n,seed_words)
    indices["uniform"]=uniform
    if source_override is not None:
        if set(source_override)!=set(indices) or any(not 0<=value<n for value in source_override.values()):
            raise ValueError("invalid parity source override")
        indices=dict(source_override)
    output=dict(schema="D01-R1-scratch",seed_words=list(map(int,seed_words)),
                uniform_namespace=NAMESPACE,uniform_stream=0,
                source_semantics="seeded uniform draw, native bounded deterministic central/peripheral rank",
                source_override=source_override is not None,
                seeded_uniform_vertex=uniform,times=times.tolist(),sources={})
    raw={}
    for name,source in indices.items():
        x0=np.zeros(n);x0[source]=1.
        spatial=SpatialSummary(adj,source)
        heat_fields=[x0.copy()]
        heat_fields.extend(expm_multiply(-float(t)*lap,x0) for t in times[1:])
        probabilities=[]; heat=[]
        for t,x in zip(times,heat_fields):
            p,check=probability(x,degree,np.sqrt(degree[source]))
            probabilities.append(p)
            heat.append(dict(time=float(t),ordinary_sum=float(x.sum()),
                             degree_weighted_mass=check["raw_mass"],l2=float(np.linalg.norm(x)),
                             squared_field=spatial.summary(x,x*x),
                             probability_mass=spatial.summary(p,p),mass_check=check))
        waves=[]; raw_waves={}
        for kappa in kappas:
            for dt in dts:
                fields=[x0.copy()]; synchronized=[np.zeros(n)]; backward=[np.zeros(n)]
                rows=[]
                energy0=float(kappa*(x0@(lap@x0)))
                def append_row(t,x,v,vback):
                    centered=float(v@v+kappa*(x@(lap@x)))
                    previous=float(vback@vback+kappa*(x@(lap@x)))
                    local=energy_density(edges,degree,x,v,kappa)
                    legacy_local=energy_density(edges,degree,x,vback,kappa)
                    if abs(local.sum()-centered)>1e-10*max(centered,1e-14):
                        raise ArithmeticError("local energy mismatch")
                    rows.append(dict(time=float(t),centered_energy=centered,
                                     legacy_half_step_energy=previous,energy0=energy0,
                                     centered_energy_quantile_radius=spatial.radii(local),
                                     legacy_energy_quantile_radius=spatial.radii(legacy_local),
                                     amplitude=spatial.summary(x,x*x),
                                     centered_velocity_l2=float(np.linalg.norm(v)),
                                     legacy_half_step_velocity_l2=float(np.linalg.norm(vback)),
                                     centered_relative_energy_error=abs(centered-energy0)/max(energy0,1e-14)))
                append_row(0.,x0,synchronized[0],backward[0])
                x=x0.copy()
                targets={int(round(t/dt)):t for t in times[1:]}
                for step in range(1,max(targets)+1):
                    xnew=2*x-xprev-kappa*dt*dt*(lap@x) if step>1 else x-.5*kappa*dt*dt*(lap@x)
                    vback=(xnew-x)/dt
                    xprev,x=x,xnew
                    if step in targets:
                        v=vback-.5*dt*kappa*(lap@x)
                        append_row(targets[step],x,v,vback)
                        fields.append(x.copy());synchronized.append(v.copy());backward.append(vback.copy())
                waves.append(dict(kappa=kappa,dt=dt,rows=rows,
                                  amplitude_arrivals=arrivals(times,fields)))
                if capture:
                    raw_waves[(kappa,dt)]=(fields,synchronized,backward)
        output["sources"][name]=dict(source_vertex=source,source_rank_mean_distance=float(np.mean(rank)),
                                    heat=heat,heat_amplitude_arrivals=arrivals(times,heat_fields),
                                    heat_probability_arrivals=arrivals(times,probabilities),wave=waves)
        if capture:
            raw[name]=dict(heat=heat_fields,wave=raw_waves)
    return output,raw
