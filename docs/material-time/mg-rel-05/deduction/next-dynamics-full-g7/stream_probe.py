"""D01-R3 streaming corrected fixed-graph fields and exact legacy view."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse.linalg import expm_multiply

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"next-decision-N-correction"))
from corrected import (scaling,SpatialSummary,probability,arrivals,grid,validated_graph,
                       uniform_vertex,NAMESPACE,THRESHOLDS)


class OrderedEnergy:
    """Match the native edge accumulation order with bounded vectorized work."""
    def __init__(self,edges,degree):
        undirected=np.sort(edges,axis=1)
        order=np.argsort(undirected[:,0],kind="stable")
        self.u,self.v=undirected[order].T
        self.endpoints=np.column_stack((self.u,self.v)).ravel()
        self.scale=np.sqrt(degree)

    def density(self,field,velocity,kappa):
        scaled=field/self.scale
        half=.5*(float(kappa)*(scaled[self.u]-scaled[self.v])**2)
        density=velocity**2
        np.add.at(density,self.endpoints,np.repeat(half,2))
        return density


def stream_propagate(n,edges,seed_words,*,legacy_sources=False,
                     times=(.25,.5,1.,2.),kappas=tuple(scaling.KAPPAS),dts=tuple(scaling.DT_STEPS),source_override=None):
    times=grid(times,kappas,dts)
    if len(dts)!=2 or not dts[0]>dts[1]:
        raise ValueError("two fixed steps coarse then fine required for native parity")
    edges,adj,degree,lap=validated_graph(n,edges)
    native,rank=scaling._source_vectors(n,edges)
    indices={key:int(vec.argmax()) for key,vec in native.items()}
    uniform=uniform_vertex(n,seed_words)
    if not legacy_sources:
        indices["uniform"]=uniform
    if source_override is not None:
        if legacy_sources or set(source_override)!=set(indices) or source_override["uniform"]!=uniform or any(not isinstance(value,int) or not 0<=value<n for value in source_override.values()):
            raise ValueError("invalid verified baseline source override")
        indices=dict(source_override)
    energy_density=OrderedEnergy(edges,degree)
    sqrt_degree=np.sqrt(degree)
    legacy={}; output=dict(schema="D01-R3-fixed-propagation",seed_words=list(map(int,seed_words)),
                           uniform_namespace=NAMESPACE,seeded_uniform_vertex=uniform,
                           legacy_same_source_override=legacy_sources,
                           source_policy=("legacy engineering source override" if legacy_sources
                                          else "verified baseline-paired sources" if source_override is not None
                                          else "seeded uniform draw, native deterministic rank"),
                           times=times.tolist(),sources={})
    for name,source in indices.items():
        x0=np.zeros(n);x0[source]=1.
        spatial=SpatialSummary(adj,source)
        heat_fields=[x0.copy()]
        heat_fields.extend(expm_multiply(-float(t)*lap,x0) for t in times[1:])
        probabilities=[]; heat=[]; old_heat=[]
        for i,(t,x) in enumerate(zip(times,heat_fields)):
            p,check=probability(x,degree,sqrt_degree[source])
            probabilities.append(p)
            squared=spatial.summary(x,x*x)
            ordinary=float(x.sum()); weighted=float(sqrt_degree@x); norm=float(np.linalg.norm(x))
            if i:
                old_heat.append(dict(time=float(t),ordinary_sum=ordinary,degree_weighted_mass=weighted,
                                     radius=squared,l2=norm))
            heat.append(dict(time=float(t),ordinary_sum=ordinary,degree_weighted_mass=check["raw_mass"],
                             l2=norm,squared_field=squared,probability_mass=spatial.summary(p,p),mass_check=check))
        old_arrival=scaling._arrival_curve(times[1:],heat_fields[1:],THRESHOLDS)
        heat_amplitude=arrivals(times,heat_fields)
        heat_probability=arrivals(times,probabilities)
        del probabilities,heat_fields
        old_waves=[];waves=[];dt_halving=[]
        for kappa in kappas:
            coarse_fields=None
            for dt in dts:
                fields=[x0.copy()]
                old_rows=[]; rows=[]
                energy0=float(kappa*(x0@(lap@x0)))
                def measure(t,x,v,vback):
                    centered=float(v@v+kappa*(x@(lap@x)))
                    previous=float(vback@vback+kappa*(x@(lap@x)))
                    amplitude=spatial.summary(x,x*x)
                    density=energy_density.density(x,v,kappa)
                    previous_density=energy_density.density(x,vback,kappa)
                    if abs(density.sum()-centered)>1e-10*max(centered,1e-14):
                        raise ArithmeticError("centered local energy mismatch")
                    old_radius=spatial.radii(previous_density)
                    field_norm=float(np.linalg.norm(x))
                    previous_norm=float(np.linalg.norm(vback))
                    if t>0:
                        old_rows.append(dict(time=float(t),energy=previous,energy0=energy0,
                            relative_energy_residual=abs(previous-energy0)/max(abs(energy0),1e-14),
                            energy_quantile_radius=old_radius,
                            amplitude_threshold_radius=amplitude["threshold_radius"],
                            amplitude_tail_fraction=amplitude["tail_fraction"],field_l2=field_norm,
                            velocity_l2=previous_norm))
                    rows.append(dict(time=float(t),centered_energy=centered,
                        legacy_half_step_energy=previous,energy0=energy0,
                        centered_energy_quantile_radius=spatial.radii(density),
                        legacy_energy_quantile_radius=old_radius,amplitude=amplitude,field_l2=field_norm,
                        centered_velocity_l2=float(np.linalg.norm(v)),
                        legacy_half_step_velocity_l2=previous_norm,
                        centered_relative_energy_error=abs(centered-energy0)/max(abs(energy0),1e-14)))
                measure(0.,x0,np.zeros(n),np.zeros(n))
                x=x0.copy()
                targets={int(round(t/dt)):t for t in times[1:]}
                for step in range(1,max(targets)+1):
                    xnew=2*x-xprev-kappa*dt*dt*(lap@x) if step>1 else x-.5*kappa*dt*dt*(lap@x)
                    vback=(xnew-x)/dt
                    xprev,x=x,xnew
                    if step in targets:
                        v=vback-.5*dt*kappa*(lap@x)
                        measure(targets[step],x,v,vback)
                        fields.append(x.copy())
                old_waves.append(dict(kappa=kappa,dt=dt,rows=old_rows))
                waves.append(dict(kappa=kappa,dt=dt,rows=rows,amplitude_arrivals=arrivals(times,fields)))
                if coarse_fields is None:
                    coarse_fields=fields
                else:
                    for t,a,b in zip(times[1:],coarse_fields[1:],fields[1:]):
                        dt_halving.append(dict(kappa=kappa,time=float(t),dt_coarse=dts[0],dt_fine=dts[1],
                            relative_l2_difference=float(np.linalg.norm(a-b)/max(np.linalg.norm(b),1e-14))))
                    del coarse_fields
                del fields
        source_rank=float(np.mean(rank))
        legacy[name]=dict(source_vertex=source,source_weight=1.0,heat=old_heat,heat_arrival=old_arrival,
                          wave=old_waves,dt_halving=dt_halving,source_rank_mean_distance=source_rank)
        output["sources"][name]=dict(source_vertex=source,heat=heat,heat_amplitude_arrivals=heat_amplitude,
                                     heat_probability_arrivals=heat_probability,wave=waves,dt_halving=dt_halving,
                                     source_rank_mean_distance=source_rank)
    return legacy,output
