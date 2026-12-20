"""Independent exact controls and frozen observation parity."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from corrected import HERE,scaling,propagate,uniform_vertex,NAMESPACE
import sys
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import incidence,path
from fronts import wave


def checks():
    rows=[]
    for graph,n,edges in (("K2",2,[(0,1)]),("path17",17,path(17)),
                         ("star32",32,[(0,i) for i in range(1,32)])):
        edges=np.asarray(edges)
        _,degree,operator,_=incidence(n,edges)
        values,vectors=eigh(operator.toarray())
        adj=scaling._adjacency(n,edges)
        legacy=scaling.propagation(n,edges)
        ids={key:int(value["source"].argmax()) for key,value in legacy.items()}
        result,raw=propagate(n,edges,[0,n],source_override=ids,capture=True)
        for key,source in ids.items():
            x0=legacy[key]["source"]
            coefficients=vectors.T@x0
            heat_error=old_heat_error=0.
            for i,(time,record,field) in enumerate(zip(result["times"],result["sources"][key]["heat"],raw[key]["heat"])):
                exact=vectors@(np.exp(-time*values)*coefficients)
                heat_error=max(heat_error,float(np.max(abs(exact-field))))
                if i:
                    old=legacy[key]["heat"][i-1]
                    old_heat_error=max(old_heat_error,float(np.max(abs(old-field))))
                    assert record["squared_field"]==scaling._radius_summary(adj,source,old)
            assert heat_error<=1e-12 and old_heat_error<=1e-12
            for k,dt,acc in legacy[key]["waves"]:
                current=next(x for x in result["sources"][key]["wave"] if x["kappa"]==k and x["dt"]==dt)
                fields,velocities,backward=raw[key]["wave"][(k,dt)]
                field_error=velocity_error=old_field=old_vel=old_energy=0.
                for i,(time,x,v,e,e0) in enumerate(acc,1):
                    field,velocity=wave(values,vectors,x0,time,k)
                    field_error=max(field_error,float(np.linalg.norm(fields[i]-field)))
                    velocity_error=max(velocity_error,float(np.linalg.norm(velocities[i]-velocity)))
                    old_field=max(old_field,float(np.max(abs(x-fields[i]))))
                    old_vel=max(old_vel,float(np.max(abs(v-backward[i]))))
                    old_energy=max(old_energy,abs(e-current["rows"][i]["legacy_half_step_energy"]))
                    assert current["rows"][i]["amplitude"]==scaling._radius_summary(adj,source,x)
                    # Compare exact same legacy local energy semantics, excluding tie-sensitive
                    # energy-radius index where a quantile is mathematically exactly on a bin.
                    legacy_density=scaling._energy_density(adj,x,v,k)
                    assert abs(legacy_density.sum()-e)<1e-10
                assert max(old_field,old_vel,old_energy)<=1e-12
                rows.append(dict(graph=graph,source=source,source_class=key,kappa=k,dt=dt,
                                 heat_exact_error=heat_error,heat_legacy_error=old_heat_error,
                                 wave_field_exact_error=field_error,centered_velocity_exact_error=velocity_error,
                                 wave_field_legacy_error=old_field,wave_backward_legacy_error=old_vel,
                                 wave_energy_legacy_error=old_energy))
            if graph=="path17" and source==0:
                row=result["sources"][key]["heat"][3]
                assert row["time"]==1.
                assert list(row["probability_mass"]["quantile_radius"].values())==[1,2,3]
                assert list(row["squared_field"]["quantile_radius"].values())==[0,1,2]
    minimum={"field":float("inf"),"velocity":float("inf")}
    for row in rows:
        if row["dt"]!=.125:
            continue
        fine=next(x for x in rows if all(x[k]==row[k] for k in ("graph","source_class","kappa")) and x["dt"]==.0625)
        for name,metric in (("field","wave_field_exact_error"),("velocity","centered_velocity_exact_error")):
            if row[metric]>1e-12:
                ratio=row[metric]/fine[metric]
                minimum[name]=min(minimum[name],ratio)
                assert ratio>=3.5,(row,metric,ratio)
    count=np.zeros(17,int)
    for i in range(4096):
        actual=uniform_vertex(17,[i])
        expected=int(np.random.Generator(np.random.PCG64(np.random.SeedSequence([NAMESPACE,i,0]))).integers(17))
        assert actual==expected
        count[actual]+=1
    return dict(rows=rows,minimum_step_halving_ratio=minimum,uniform_seed_counts=count.tolist())


if __name__=="__main__":
    result=checks()
    target=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"controls.json"
    target.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(result["minimum_step_halving_ratio"])
