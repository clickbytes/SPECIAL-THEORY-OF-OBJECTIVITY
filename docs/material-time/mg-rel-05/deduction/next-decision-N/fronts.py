"""Small exact heat/wave source and front semantics controls for D01."""
import csv
import json
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.csgraph import shortest_path
from admissibility import HERE, OUTPUT, NS, incidence, path
import scaling

TIMES=(.25,.5,1.,2.)
QUANTILES=(.5,.9,.99)
THRESHOLDS=(1e-3,1e-4,1e-5)


def radius(dist, mass):
    order=np.argsort(dist,kind="stable")
    cumulative=np.cumsum(mass[order])/mass.sum()
    return [int(dist[order[min(np.searchsorted(cumulative,q),len(order)-1)]])
            for q in QUANTILES]


def energy_density(edges,degree,field,velocity,kappa):
    out=velocity**2
    for u,v in edges:
        term=.5*kappa*(field[u]/np.sqrt(degree[u])-field[v]/np.sqrt(degree[v]))**2
        out[u]+=term;out[v]+=term
    return out


def wave(values,vectors,x0,time,kappa):
    freq=np.sqrt(kappa*np.maximum(values,0))
    coefficient=vectors.T@x0
    return vectors@(np.cos(freq*time)*coefficient),vectors@(-freq*np.sin(freq*time)*coefficient)


def main():
    rows=[]; summary=[]
    for name,n,edges,sites in (("path17",17,path(17),[0,8]),
                               ("star32",32,[(0,i) for i in range(1,32)],[0,1])):
        edges=np.asarray(edges)
        lap,degree,norm,null=incidence(n,edges)
        values,vectors=eigh(norm.toarray())
        adj=scaling._adjacency(n,edges)
        frozen=scaling.propagation(n,edges,times=TIMES,kappas=(1.,),dts=(.125,.0625))
        random_site=int(np.random.default_rng([NS,2,n]).integers(n))
        # Deduplicate the prospective endpoint/center/random fixtures.
        for source in sorted(set(sites+[random_site])):
            dist=shortest_path(abs(lap),unweighted=True,indices=source)
            x0=np.eye(n)[source]
            coeff=vectors.T@x0
            exact_fields=[x0]
            for t in TIMES:
                heat=vectors@(np.exp(-t*values)*coeff)
                exact_fields.append(heat)
                actual=scaling._advance_heat(n,edges,x0,t)
                mass=np.sqrt(degree)*heat/np.sqrt(degree[source])
                assert mass.min()>-1e-14 and abs(mass.sum()-1)<1e-12
                assert np.max(abs(actual-heat))<1e-12
                a=radius(dist,mass.clip(min=0))
                b=radius(dist,heat**2)
                recorded=scaling._radius_summary(adj,source,actual)["quantile_radius"]
                assert b==list(recorded.values())
                rows.append(dict(graph=name,source=source,time=t,mass_q50=a[0],
                                 mass_q90=a[1],mass_q99=a[2],field2_q50=b[0],
                                 field2_q90=b[1],field2_q99=b[2],
                                 heat_error=float(np.max(abs(actual-heat))),
                                 mass_error=float(abs(mass.sum()-1))))
            arrival=scaling._arrival_curve((0.,*TIMES),exact_fields,THRESHOLDS)
            assert all(x["detected"]+x["censored"]==n for x in arrival)
            summary.append(dict(graph=name,source=source,seeded_uniform=(source==random_site),
                                radii_semantic_difference=sum(any(row[f"mass_q{q}"]!=row[f"field2_q{q}"]
                                                                 for q in (50,90,99))
                                                              for row in rows if row["graph"]==name and row["source"]==source),
                                arrival=arrival))
        for class_name,data in frozen.items():
            source=int(data["source"].argmax())
            x0=data["source"]
            for kappa,dt,acc in data["waves"]:
                for t,field,backward_velocity,energy,e0 in acc:
                    exact_field,exact_v=wave(values,vectors,x0,t,kappa)
                    exact_half_v=wave(values,vectors,x0,t-dt/2,kappa)[1]
                    synchronized_field,synchronized_v,check=scaling._advance_wave(n,edges,x0,np.zeros(n),
                                                                                  dt,kappa,t)
                    density=energy_density(edges,degree,exact_field,exact_v,kappa)
                    exact_energy=float(exact_v@exact_v+kappa*exact_field@(norm@exact_field))
                    assert abs(density.sum()-exact_energy)<1e-12
                    assert abs(exact_energy-e0)<1e-12
                    summary.append(dict(graph=name,source=source,source_class=class_name,time=t,dt=dt,
                                        frozen_field_error=float(np.linalg.norm(field-exact_field)),
                                        frozen_velocity_error=float(np.linalg.norm(backward_velocity-exact_v)),
                                        frozen_half_velocity_error=float(np.linalg.norm(backward_velocity-exact_half_v)),
                                        frozen_energy_relative_error=float(abs(energy-e0)/e0),
                                        synchronized_field_error=float(np.linalg.norm(synchronized_field-exact_field)),
                                        synchronized_velocity_error=float(np.linalg.norm(synchronized_v-exact_v)),
                                        synchronized_energy_relative_error=float(abs(check["energy1"]-e0)/e0)))
    (OUTPUT/"fronts.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    with (OUTPUT/"fronts.csv").open("w") as stream:
        writer=csv.DictWriter(stream,lineterminator="\n",fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)


if __name__=="__main__":
    main()
