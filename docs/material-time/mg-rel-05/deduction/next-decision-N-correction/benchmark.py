"""Equal input/source workload benchmark. Each measurement gets a fresh process."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time

import numpy as np
from corrected import HERE,scaling,propagate
sys.path.insert(0,str(HERE.parent/"next-decision-N"))
from admissibility import hierarchical


def legacy(n,edges):
    raw=scaling.propagation(n,edges)
    adj=scaling._adjacency(n,edges)
    degree=np.array([len(row) for row in adj],float)
    output={}
    for key,source in raw.items():
        s=int(source["source"].argmax())
        heat=[]
        for t,x in zip((.25,.5,1.,2.),source["heat"]):
            heat.append(dict(time=t,ordinary_sum=float(x.sum()),
                             degree_weighted_mass=float(np.sqrt(degree)@x),l2=float(np.linalg.norm(x)),
                             squared_field=scaling._radius_summary(adj,s,x)))
        wave=[]
        for k,dt,acc in source["waves"]:
            rows=[]
            for t,x,v,e,e0 in acc:
                rows.append(dict(time=t,legacy_half_step_energy=e,energy0=e0,
                                 legacy_energy_quantile_radius=scaling._energy_radius_summary(
                                     adj,s,scaling._energy_density(adj,x,v,k)),
                                 amplitude=scaling._radius_summary(adj,s,x),
                                 legacy_half_step_velocity_l2=float(np.linalg.norm(v))))
            wave.append(dict(kappa=k,dt=dt,rows=rows))
        output[key]=dict(source_vertex=s,heat=heat,wave=wave,
                         heat_amplitude_arrivals=scaling._arrival_curve((.25,.5,1.,2.),
                                                                        source["heat"],scaling.THRESHOLDS))
    return dict(sources=output)


def worker(grammar,g,method,path):
    n,edges=hierarchical(grammar,g)
    edges=np.asarray(edges)
    ids={key:int(value.argmax()) for key,value in scaling._source_vectors(n,edges)[0].items()}
    start=time.perf_counter()
    if method=="legacy":
        record=legacy(n,edges)
    else:
        record,_=propagate(n,edges,[grammar,g],source_override=ids)
    seconds=time.perf_counter()-start
    payload=json.dumps(record,separators=(",",":"),allow_nan=False).encode()
    Path(path).write_bytes(payload)
    print(json.dumps(dict(g=g,root=grammar,method=method,n=n,m=len(edges),seconds=seconds,
                          peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          bytes=len(payload),graph_hash=hashlib.sha256(edges.astype("<i4").tobytes()).hexdigest(),
                          source_ids=ids)))


def parity(old,new):
    errors=[];categorical_mismatches=[];ties=[]
    for key,a in old["sources"].items():
        b=new["sources"][key]
        assert a["source_vertex"]==b["source_vertex"]
        for x,y in zip(a["heat"],b["heat"][1:]):
            for k in ("ordinary_sum","degree_weighted_mass","l2"):
                errors.append(abs(x[k]-y[k]))
            for k in ("quantile_radius","threshold_radius"):
                if x["squared_field"][k]!=y["squared_field"][k]:
                    categorical_mismatches.append(dict(source=key,metric="heat."+k,time=x["time"]))
            for q,v in x["squared_field"]["tail_fraction"].items():
                errors.append(abs(v-y["squared_field"]["tail_fraction"][q]))
        for x,y in zip(a["wave"],b["wave"]):
            assert (x["kappa"],x["dt"])==(y["kappa"],y["dt"])
            for p,q in zip(x["rows"],y["rows"][1:]):
                for k in ("legacy_half_step_energy","energy0","legacy_half_step_velocity_l2"):
                    errors.append(abs(p[k]-q[k]))
                for k in ("quantile_radius","threshold_radius"):
                    if p["amplitude"][k]!=q["amplitude"][k]:
                        categorical_mismatches.append(dict(source=key,metric="wave."+k,time=p["time"],
                                                           kappa=x["kappa"],dt=x["dt"]))
                for t,v in p["amplitude"]["tail_fraction"].items():
                    errors.append(abs(v-q["amplitude"]["tail_fraction"][t]))
                if p["legacy_energy_quantile_radius"]!=q["legacy_energy_quantile_radius"]:
                    ties.append(dict(source=key,time=p["time"],kappa=x["kappa"],dt=x["dt"],
                                     old=p["legacy_energy_quantile_radius"],new=q["legacy_energy_quantile_radius"]))
    return dict(max_numeric_discrepancy=float(max(errors)),legacy_amplitude_mismatches=categorical_mismatches,
                legacy_energy_radius_mismatches=ties)


def run(output):
    rows=[];comparisons=[]
    with tempfile.TemporaryDirectory() as tmp:
        for root in (0,1):
            for g in (3,4,5):
                for repeat in range(2):
                    pair={}
                    for method in (("legacy","corrected") if repeat==0 else ("corrected","legacy")):
                        path=Path(tmp)/f"{method}.json"
                        record=json.loads(subprocess.check_output([sys.executable,__file__,"worker",
                                                                  str(root),str(g),method,str(path)]))
                        record["repeat"]=repeat
                        rows.append(record)
                        pair[method]=(record,json.loads(path.read_text()))
                    assert pair["legacy"][0]["graph_hash"]==pair["corrected"][0]["graph_hash"]
                    assert pair["legacy"][0]["source_ids"]==pair["corrected"][0]["source_ids"]
                    result=parity(pair["legacy"][1],pair["corrected"][1])
                    comparisons.append(dict(root=root,g=g,repeat=repeat,**result))
                    print(root,g,repeat,round(pair["legacy"][0]["seconds"],3),
                          round(pair["corrected"][0]["seconds"],3),flush=True)
    Path(output).write_text(json.dumps(dict(rows=rows,comparisons=comparisons),indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":
        _,_,root,g,method,path=sys.argv
        worker(int(root),int(g),method,path)
    else:
        run(sys.argv[1] if len(sys.argv)>1 else HERE/"benchmark.json")
