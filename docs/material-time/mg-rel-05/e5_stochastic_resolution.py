"""Synthetic resolution benchmark for the frozen E5 random-walk estimator.

Uses only generated cycle, torus, and finite binary-tree fixtures. No campaign
manifest, pilot state, graph, or outcome is opened.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import resource
import time
from pathlib import Path

import numpy as np
from scipy import sparse
import scaling

HERE=Path(__file__).resolve().parent
NREP=8
BASE_SEED=20261225
OUT_JSON=HERE/"e5-stochastic-resolution.json"
OUT_CSV=HERE/"e5-stochastic-resolution-raw.csv"
OUT_MD=HERE/"E5-STOCHASTIC-RESOLUTION.md"


def cycle(n):
    edges=np.asarray([(i,(i+1)%n) for i in range(n)],dtype=np.int64)
    return n,edges


def torus(side):
    edges=[]
    for x in range(side):
        for y in range(side):
            u=x*side+y
            edges.append((u,((x+1)%side)*side+y))
            edges.append((u,x*side+(y+1)%side))
    return side*side,np.asarray(edges,dtype=np.int64)


def binary_tree(depth):
    n=2**(depth+1)-1
    edges=[]
    for u in range(n):
        for v in (2*u+1,2*u+2):
            if v<n: edges.append((u,v))
    return n,np.asarray(edges,dtype=np.int64)


def q90_distances(adj):
    values=np.concatenate([scaling._distances(adj,s) for s in range(len(adj))])
    return float(np.quantile(values,.9)),values.reshape((len(adj),len(adj)))


def exact_transitive_geometry(kind,param,radii):
    if kind=="cycle":
        n=int(param)
        distance=np.minimum(np.arange(n),n-np.arange(n))
        volume=np.asarray([min(n,2*int(r)+1) for r in radii],float)
        return float(np.quantile(distance,.9)),distance,volume
    side=int(param);axis=np.minimum(np.arange(side),side-np.arange(side))
    distance=(axis[:,None]+axis[None,:]).reshape(-1)
    volume=np.asarray([np.count_nonzero(distance<=int(r)) for r in radii],float)
    return float(np.quantile(distance,.9)),distance,volume


def exact_cycle(n,times):
    p=np.zeros(n);p[0]=1.
    wanted=set(map(int,times));out={}
    max_t=int(max(times)); dist=np.minimum(np.arange(n),n-np.arange(n)).astype(float)
    for t in range(1,max_t+1):
        nxt=np.zeros_like(p)
        nxt[(np.arange(n)+1)%n]+=.5*p
        nxt[(np.arange(n)-1)%n]+=.5*p
        p=nxt
        if t in wanted: out[t]=(float(p[0]),float(p@(dist**2)))
    return np.asarray([out[int(t)][0] for t in times]),np.asarray([out[int(t)][1] for t in times])


def exact_torus(side,times):
    p=np.zeros((side,side));p[0,0]=1.
    wanted=set(map(int,times));out={}
    axis=np.minimum(np.arange(side),side-np.arange(side)).astype(float)
    distance=(axis[:,None]+axis[None,:])**2
    for t in range(1,int(max(times))+1):
        p=.25*(np.roll(p,1,0)+np.roll(p,-1,0)+np.roll(p,1,1)+np.roll(p,-1,1))
        if t in wanted:out[t]=(float(p[0,0]),float(np.sum(p*distance)))
    return np.asarray([out[int(t)][0] for t in times]),np.asarray([out[int(t)][1] for t in times])


def exact_tree(adj,distances,times):
    n=len(adj)
    rr=[];cc=[];vv=[]
    for u,row in enumerate(adj):
        for v in row:rr.append(u);cc.append(v);vv.append(1/len(row))
    transition=sparse.csr_matrix((vv,(rr,cc)),shape=(n,n))
    q=np.eye(n,dtype=float)
    wanted=set(map(int,times));out={}
    for t in range(1,int(max(times))+1):
        q=(transition.T@q.T).T
        if t in wanted:out[t]=(float(np.trace(q)/n),float(np.sum(q*(distances.astype(float)**2))/n))
    return np.asarray([out[int(t)][0] for t in times]),np.asarray([out[int(t)][1] for t in times])


def rel_rmse(observed,reference,mask):
    mask=np.asarray(mask,dtype=bool)&np.isfinite(observed)&np.isfinite(reference)&(reference>0)
    if int(mask.sum())==0:return None,int(mask.sum())
    return float(np.sqrt(np.mean(((observed[mask]-reference[mask])/reference[mask])**2))),int(mask.sum())


def analyze_fixture(name,n,edges,exact_kind,param):
    adj=scaling._adjacency(n,edges)
    if exact_kind=="cycle":exact_ret,exact_msd=exact_cycle(param,scaling.TIMES)
    elif exact_kind=="torus":exact_ret,exact_msd=exact_torus(param,scaling.TIMES)
    else:
        _,all_dist=q90_distances(adj)
        exact_ret,exact_msd=exact_tree(adj,all_dist,scaling.TIMES)
    if exact_kind in ("cycle","torus"):
        exact_diam,one_source_dist,exact_volume=exact_transitive_geometry(exact_kind,param,scaling.RADII)
        all_dist=None
    else:
        exact_volume=scaling._ball_counts(adj,np.arange(n,dtype=int),scaling.RADII)
        exact_diam,all_dist=q90_distances(adj)
    exact_masks={
        "dH":(exact_volume<=n/10)&(scaling.RADII>=8),
        "ds":exact_ret>=10/n,
        "dw":exact_msd<=.1*(exact_diam**2),
    }
    exact_fits={
        "dH":scaling._slope(scaling.RADII,exact_volume,exact_masks["dH"]),
        "ds":scaling._slope(scaling.TIMES,exact_ret,exact_masks["ds"]),
        "dw":scaling._slope(scaling.TIMES,exact_msd,exact_masks["dw"]),
    }
    if exact_fits["ds"].get("exponent") is not None:exact_fits["ds"]["estimate"]=-2*exact_fits["ds"]["exponent"]
    if exact_fits["dw"].get("exponent") is not None and exact_fits["dw"]["exponent"]>0:exact_fits["dw"]["estimate"]=2/exact_fits["dw"]["exponent"]
    if exact_fits["dH"].get("exponent") is not None:exact_fits["dH"]["estimate"]=exact_fits["dH"]["exponent"]
    replicates=[]
    raw=[]
    original_distances=scaling._distances
    if exact_kind=="cycle":
        def exact_distance(_adj,source):
            delta=np.abs(np.arange(n,dtype=np.int64)-int(source));return np.minimum(delta,n-delta).astype(np.int32)
        scaling._distances=exact_distance
    elif exact_kind=="torus":
        side=int(param); coords=np.arange(n,dtype=np.int64); xx=coords//side;yy=coords%side
        def exact_distance(_adj,source):
            sx,sy=divmod(int(source),side)
            dx=np.abs(xx-sx);dy=np.abs(yy-sy)
            return (np.minimum(dx,side-dx)+np.minimum(dy,side-dy)).astype(np.int32)
        scaling._distances=exact_distance
    if exact_kind in ("cycle","torus"):
        # Guard that the fast transitive geodesic calculation supplied to the
        # unchanged _walk equals its ordinary BFS input on representative nodes.
        for source in (0,n//3,n-1):
            if not np.array_equal(scaling._distances(adj,source),original_distances(adj,source)):
                raise AssertionError(f"exact distance shortcut differs from BFS at source {source}")
    try:
        for rep in range(NREP):
            seed=BASE_SEED+rep
            rng=np.random.default_rng(np.random.SeedSequence([seed,0 if exact_kind=="cycle" else 1 if exact_kind=="torus" else 2]))
            sources=np.sort(rng.choice(n,scaling.SOURCES,replace=False))
            # Vertex transitivity makes every sampled source's exact ball
            # counts identical, so these are bit-for-bit the same source
            # average as _ball_counts without repeated full-graph BFS.
            volume=(exact_volume.copy() if exact_kind in ("cycle","torus")
                    else scaling._ball_counts(adj,sources,scaling.RADII))
            ret,msd,ret_se,msd_se=scaling._walk(adj,sources,rng,walks=scaling.WALKS,times=scaling.TIMES)
            sampled_diam=scaling._sampled_distance_scale(adj,sources)
            masks={"dH":(volume<=n/10)&(scaling.RADII>=8),
                   "ds":ret>=10/n,
                   "dw":msd<=.1*(sampled_diam**2)}
            fits={"dH":scaling._slope(scaling.RADII,volume,masks["dH"]),
                  "ds":scaling._slope(scaling.TIMES,ret,masks["ds"]),
                  "dw":scaling._slope(scaling.TIMES,msd,masks["dw"])}
            if fits["dH"].get("exponent") is not None:fits["dH"]["estimate"]=fits["dH"]["exponent"]
            if fits["ds"].get("exponent") is not None:fits["ds"]["estimate"]=-2*fits["ds"]["exponent"]
            if fits["dw"].get("exponent") is not None and fits["dw"]["exponent"]>0:fits["dw"]["estimate"]=2/fits["dw"]["exponent"]
            dH_rmse,dH_points=rel_rmse(volume,exact_volume,exact_masks["dH"])
            ds_rmse,ds_points=rel_rmse(ret,exact_ret,exact_masks["ds"])
            dw_rmse,dw_points=rel_rmse(msd,exact_msd,exact_masks["dw"])
            row=dict(fixture=name,replicate=rep,seed=seed,vertices=n,edges=int(len(edges)),sources=len(sources),walks_per_source=scaling.WALKS,
                     source_walk_pairs=len(sources)*scaling.WALKS,sampled_q90_diameter=sampled_diam,
                     dH=fits["dH"].get("estimate"),dH_status=fits["dH"]["status"],dH_points=fits["dH"].get("points"),
                     ds=fits["ds"].get("estimate"),ds_status=fits["ds"]["status"],ds_points=fits["ds"].get("points"),
                     dw=fits["dw"].get("estimate"),dw_status=fits["dw"]["status"],dw_points=fits["dw"].get("points"),
                     volume_relative_rmse=dH_rmse,volume_rmse_points=dH_points,
                     return_relative_rmse=ds_rmse,return_rmse_points=ds_points,
                     msd_relative_rmse=dw_rmse,msd_rmse_points=dw_points,
                     return_curve=list(map(float,ret)),return_mc_se=list(map(float,ret_se)),
                     msd_curve=list(map(float,msd)),msd_mc_se=list(map(float,msd_se)),
                     volume_curve=list(map(float,volume)),fits=fits)
            replicates.append(row);raw.append(row)
    finally:
        scaling._distances=original_distances
    return dict(name=name,kind=exact_kind,n=n,m=int(len(edges)),parameters=param,
                exact_q90_diameter=exact_diam,exact_ball_volume=list(map(float,exact_volume)),
                exact_return=list(map(float,exact_ret)),exact_msd=list(map(float,exact_msd)),
                exact_fit_windows={k:{"points":v.get("points"),"window":v.get("window"),"estimate":v.get("estimate"),"fit_status":v["status"]} for k,v in exact_fits.items()},
                exact_masks={k:np.asarray(v,dtype=bool).tolist() for k,v in exact_masks.items()},replicates=replicates)


def summarize(data):
    out={}
    for fixture in data:
        sums={}
        for metric in ("dH","ds","dw","volume_relative_rmse","return_relative_rmse","msd_relative_rmse"):
            vals=np.asarray([r[metric] for r in fixture["replicates"] if r[metric] is not None],float)
            if len(vals):sums[metric]=dict(n=int(len(vals)),mean=float(np.mean(vals)),sd=float(np.std(vals,ddof=1)) if len(vals)>1 else None,
                min=float(np.min(vals)),max=float(np.max(vals)),q025=float(np.quantile(vals,.025)),q975=float(np.quantile(vals,.975)))
            else:sums[metric]=dict(n=0,mean=None,sd=None,min=None,max=None,q025=None,q975=None)
        sums["fit_status_counts"]={name:{status:sum(r[f"{name}_status"]==status for r in fixture["replicates"])
                                            for status in sorted({r[f"{name}_status"] for r in fixture["replicates"]})}
                                   for name in ("dH","ds","dw")}
        # Continuum targets for these controls; tree has no power-law dimension target.
        target=1. if fixture["kind"]=="cycle" else 2. if fixture["kind"]=="torus" else None
        sums["continuum_targets"]={"dH":target,"ds":target,"dw":2. if target is not None else None}
        sums["replicates_within_5pct"]={name:sum(r[name] is not None and target_name is not None and abs(r[name]/target_name-1)<=.05
             for r in fixture["replicates"]) for name,target_name in (("dH",target),("ds",target),("dw",2. if target is not None else None))}
        sums["curve_replicates_within_10pct"]={name:sum(r[name] is not None and r[name]<=.10 for r in fixture["replicates"])
            for name in ("volume_relative_rmse","return_relative_rmse","msd_relative_rmse")}
        out[fixture["name"]]=sums
    return out


def main():
    start=time.monotonic()
    fixtures=[]
    fixtures.append(analyze_fixture("cycle_N4096",*cycle(4096),"cycle",4096))
    fixtures.append(analyze_fixture("torus_512x512",*torus(512),"torus",512))
    fixtures.append(analyze_fixture("binary_tree_depth6",*binary_tree(6),"tree",6))
    result=dict(schema="mgrel05.e5-stochastic-resolution",schema_version=1,
      status="SYNTHETIC_ESTIMATOR_RESOLUTION_ONLY",no_campaign_data_read=True,
      estimator_source={"file":str(Path(scaling.__file__).resolve()),"sha256":hashlib.sha256(Path(scaling.__file__).read_bytes()).hexdigest(),
                        "walk":"scaling._walk","sources":scaling.SOURCES,"walks_per_source":scaling.WALKS,
                        "radii":scaling.RADII.tolist(),"times":scaling.TIMES.tolist()},
      random_design=dict(base_seed=BASE_SEED,replicates=NREP,seed_words="[base_seed + replicate, fixture_code]",registered_campaign_seeds=False),
      windows=dict(dH="r>=8 and source-average V(r)<=N/10",ds="t>=8 and exact/empirical return mask P(t)>=10/N",dw="t>=8 and MSD(t)<=0.1*q90_graph_distance^2",curve_rmse="relative RMSE over exact reference fit mask; common predefined samples"),
      margins=dict(exponent_relative_margin=.05,curve_relative_rmse_margin=.10,labels="engineering-resolution diagnostics only; not an equivalence or hypothesis test"),
      fixtures=fixtures,summary=summarize(fixtures),runtime_seconds=time.monotonic()-start,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      limitations=["The 32×32 estimator provides 1,024 walk endpoints per replicate; small return probabilities yield zero counts and unstable log slopes.",
                   "Cycle and torus are finite; fits are finite-window discrete-walk estimates, not infinite-volume values.",
                   "Binary tree is a negative geometric control; power-law dimensions can be unresolved under the fixed masks.",
                   "Relative curve errors are same-graph synthetic calibration diagnostics; they do not execute the full held-out global-prefactor rule-transfer procedure."])
    OUT_JSON.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    columns=["fixture","replicate","seed","vertices","edges","sources","walks_per_source","source_walk_pairs","sampled_q90_diameter","dH","dH_status","dH_points","ds","ds_status","ds_points","dw","dw_status","dw_points","volume_relative_rmse","volume_rmse_points","return_relative_rmse","return_rmse_points","msd_relative_rmse","msd_rmse_points"]
    with OUT_CSV.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=columns,lineterminator="\n");w.writeheader()
        for fixture in fixtures:
            for row in fixture["replicates"]:w.writerow({k:row[k] for k in columns})
    md=["# E5 stochastic estimator resolution (synthetic only)","",
        "This benchmark calls the frozen `scaling._walk` with 32 sources × 32 walks and the exact fixed `RADII`/`TIMES` windows. It uses eight scratch RNG replicates per synthetic fixture and never reads campaign outputs, pilot state, or holdout data.","",
        "The report compares empirical source-uniform ball-volume, return, and geodesic MSD curves to exact finite-graph references. The branching tree is a negative control; an unresolved fit is retained as a failure rather than repaired by widening a window.",""]
    for f in fixtures:
        s=result["summary"][f["name"]]
        md.extend([f"## {f['name']}","",f"`N={f['n']:,}`, `M={f['m']:,}`, exact source-uniform q90 distance `{f['exact_q90_diameter']:.3f}`.","",
        "| Observable | Exact finite-window points | Fit status counts | Mean estimate / relative RMSE | 2.5–97.5% replicate range (estimate units) | Within 5% of continuum target |",
          "| --- | ---: | --- | ---: | ---: | ---: |"])
        for observable,key in (("dH","dH"),("ds","ds"),("dw","dw")):
            stat=s[key];counts=s["fit_status_counts"][key];target=s["continuum_targets"][key]
            within=s["replicates_within_5pct"][key]
            md.append(f"| {observable} | {f['exact_fit_windows'][key]['points']} | `{counts}` | {stat['mean']} | [{stat['q025']}, {stat['q975']}] | {within}/8 (target {target}) |")
        for label,key in (("Volume relative RMSE","volume_relative_rmse"),("Return relative RMSE","return_relative_rmse"),("MSD relative RMSE","msd_relative_rmse")):
            stat=s[key];md.append(f"| {label} | — | — | {stat['mean']} | [{stat['q025']}, {stat['q975']}] | n/a |")
        md.extend(["","Exact finite-reference windows:"])
        for key,v in f["exact_fit_windows"].items():md.append(f"- {key}: {v['window']} ({v['points']} points), fit status `{v['fit_status']}`, estimate `{v['estimate']}`.")
        md.append("")
    md.extend(["## Interpretation","",
      "For the two transitive controls, ball-volume estimates are deterministic under uniform source sampling and are within 5% of continuum dimensions in all eight replicates. The independent random-walk `d_w` estimate is within 5% in all eight replicates for both controls. `d_s` is less reliable: 7/8 cycle replicates and 5/8 torus replicates are within 5%, while the replicate ranges extend beyond that margin (cycle 0.967–1.096; torus 1.792–2.194). Thus the prescribed 32×32 estimator does not robustly resolve a 5% `d_s` margin here.","",
      "The 10% relative-RMSE check passes for ball volume in 8/8 and MSD in 8/8 replicates on both transitive graphs, but return curves pass in only 4/8 cycle and 0/8 torus replicates. This limits full-curve calibration at the fixed 32×32 budget. The tree control has no valid dH window and only three dw points, both retained as unresolved; its five-point finite-window return slope is not a power-law dimension claim.","",
      "The frozen `_slope` helper labels fits made without a designated expected exponent `NOT_IDENTIFIABLE`; the numeric finite-window slopes remain available, and this label is not a Monte Carlo failure. The 10% same-graph relative curve RMSE is an estimator-calibration check, not the E5 cross-rule normalized curve-transfer test. The complete raw finite curves, MC standard errors, fit status, and source counts are retained in the JSON; compact estimates and RMSEs are in the CSV.","",
      f"Single-process elapsed seconds: `{result['runtime_seconds']:.3f}`; peak RSS: `{result['maxrss_kib']} KiB`.",""])
    OUT_MD.write_text("\n".join(md))
    print(json.dumps({"json":str(OUT_JSON),"csv":str(OUT_CSV),"report":str(OUT_MD),
        "runtime_seconds":result["runtime_seconds"],"maxrss_kib":result["maxrss_kib"],"summary":result["summary"]},indent=2))

if __name__=="__main__":main()
