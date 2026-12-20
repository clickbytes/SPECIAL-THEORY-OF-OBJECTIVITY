"""Synthetic irregular-tree extension of the E5 trace return estimator study."""
from __future__ import annotations
import csv,hashlib,json,resource,time
from pathlib import Path
import numpy as np
import scaling
from e5_trace_return_benchmark import normalized_adjacency,slope_ds,summarize_probes,trace_probe_curves,NPROBES,NBOOT,SEED

HERE=Path(__file__).resolve().parent
OUT_JSON=HERE/"e5-irregular-trace-extension.json"
OUT_CSV=HERE/"e5-irregular-trace-raw.csv"
OUT_MD=HERE/"E5-IRREGULAR-TRACE-EXTENSION.md"


def binary_tree(depth):
    n=2**(depth+1)-1
    edges=[]
    for u in range(n):
        for v in (2*u+1,2*u+2):
            if v<n:edges.append((u,v))
    return n,np.asarray(edges,dtype=np.int64)


def exact_orbit_returns(S,depth,times):
    n=S.shape[0]; tmax=int(max(times));wanted={int(t):i for i,t in enumerate(times)}
    orbit_count=np.asarray([2**d for d in range(depth+1)],dtype=float)
    orbit_degree=np.asarray([2 if d==0 else 1 if d==depth else 3 for d in range(depth+1)],dtype=float)
    m=n-1;pi_by_depth=orbit_degree/(2*m)
    pi_vertices=np.repeat(pi_by_depth,orbit_count.astype(int))
    diag=np.zeros((len(times),depth+1),float)
    start=time.perf_counter()
    for d in range(depth+1):
        source=2**d-1
        x=np.zeros(n,float);x[source]=1.
        for t in range(1,tmax+1):
            x=S@x
            idx=wanted.get(t)
            if idx is not None:diag[idx,d]=x[source]
    exact_uniform=(diag@orbit_count)/n
    exact_stationary=diag@(orbit_count*pi_by_depth)
    return exact_uniform,exact_stationary,pi_vertices,diag,time.perf_counter()-start


def trace_probe_two_metrics(S,pi,times,n,nprobes,seed):
    rng=np.random.default_rng(np.random.SeedSequence([seed,n,nprobes]))
    signs=rng.choice(np.array([-1.,1.]),size=(nprobes,n))
    uniform=np.empty((nprobes,len(times)));stationary=np.empty_like(uniform)
    wanted={int(t):i for i,t in enumerate(times)};start=time.perf_counter()
    for i,z in enumerate(signs):
        x=z.copy()
        for t in range(1,int(max(times))+1):
            x=S@x
            idx=wanted.get(t)
            if idx is not None:
                uniform[i,idx]=float(z@x/n)
                stationary[i,idx]=float((pi*z)@x)
    return uniform,stationary,time.perf_counter()-start


def summary(values,exact,mask,target=None):
    mean=values.mean(axis=0)
    ds,status=slope_ds(mean,mask)
    rng=np.random.default_rng(np.random.SeedSequence([SEED,values.shape[0],len(exact),int(mask.sum())]))
    ix=rng.integers(0,values.shape[0],size=(NBOOT,values.shape[0]))
    estimates=[];errors=[]
    for row in ix:
        curve=values[row].mean(axis=0)
        fitted,_=slope_ds(curve,mask)
        if fitted is not None:estimates.append(fitted)
        errors.append(float(np.sqrt(np.mean(((curve[mask]-exact[mask])/exact[mask])**2))))
    estimates=np.asarray(estimates);errors=np.asarray(errors)
    ci=np.quantile(estimates,[.025,.975]).tolist() if len(estimates) else None
    errci=np.quantile(errors,[.025,.975]).tolist()
    return dict(mean_curve=mean.tolist(),ds_estimate=ds,ds_status=status,
        ds_ci95_probe_bootstrap=ci,
        ds_bootstrap_within_5pct_of_exact_finite_window=(float(np.mean(np.abs(estimates/target-1)<=.05)) if target is not None and len(estimates) else None),
        curve_relative_rmse=float(np.sqrt(np.mean(((mean[mask]-exact[mask])/exact[mask])**2))),
        curve_rmse_ci95_probe_bootstrap=errci,
        curve_bootstrap_within_10pct=float(np.mean(errors<=.10)),
        probe_mc_standard_error=(values.std(axis=0,ddof=1)/np.sqrt(values.shape[0])).tolist(),
        bootstrap_replicates=NBOOT,valid_ds_bootstrap=int(len(estimates)))


def main():
    start=time.perf_counter();fixtures=[]
    for depth in (6,12):
        n,edges=binary_tree(depth);S=normalized_adjacency(n,edges)
        exact_u,exact_s,pi,diag,ref_seconds=exact_orbit_returns(S,depth,scaling.TIMES)
        threshold=10/n
        mask=(exact_u>=threshold)&(exact_s>=threshold)&(scaling.TIMES>=8)
        graph=dict(name=f"binary_tree_depth{depth}",depth=depth,n=n,m=int(len(edges)),
          exact_uniform_return=exact_u.tolist(),exact_stationary_return=exact_s.tolist(),
          exact_trace_diagonal_by_depth=diag.tolist(),times=scaling.TIMES.tolist(),
          exact_uniform_mask=(exact_u>=threshold).tolist(),exact_stationary_mask=(exact_s>=threshold).tolist(),
          common_same_mask=mask.tolist(),common_times=scaling.TIMES[mask].tolist(),
          exact_finite_window_ds_uniform=slope_ds(exact_u,mask)[0],
          exact_finite_window_ds_stationary=slope_ds(exact_s,mask)[0],
          exact_reference_seconds=ref_seconds,orbit_count=[2**d for d in range(depth+1)],
          orbit_degree=[2 if d==0 else 1 if d==depth else 3 for d in range(depth+1)],
          orbit_reference='exact depth-orbit diagonal propagation: one representative per automorphism class; all vertices at depth d share S^t diagonal')
        results=[]
        for probes in NPROBES:
            u,s,elapsed=trace_probe_two_metrics(S,pi,scaling.TIMES,n,probes,SEED+depth)
            exact_ds_u=slope_ds(exact_u,mask)[0]
            exact_ds_s=slope_ds(exact_s,mask)[0]
            ur=summary(u,exact_u,mask,exact_ds_u)
            sr=summary(s,exact_s,mask,exact_ds_s)
            ur['ds_reference_scope']='exact finite-tree slope only; no continuum dimension target'
            sr['ds_reference_scope']='exact finite-tree slope only; no continuum dimension target'
            results.append(dict(probes=probes,matvecs=probes*int(max(scaling.TIMES)),elapsed_seconds=elapsed,
                                uniform_source=ur,stationary_weighted=sr))
            for i,t in enumerate(scaling.TIMES):
                fixtures.append((graph['name'],probes,int(t),float(exact_u[i]),float(u[:,i].mean()),float(u[:,i].std(ddof=1)/np.sqrt(probes)),float(exact_s[i]),float(s[:,i].mean()),float(s[:,i].std(ddof=1)/np.sqrt(probes)),bool(mask[i])))
        graph['results']=results
        fixtures_graph=graph
        fixtures_out=fixtures_graph
        # Store once per tree, after all probe runs.
        fixtures_graph.pop('exact_trace_diagonal_by_depth',None) if False else None
        if 'tree_graphs' not in locals():tree_graphs=[]
        tree_graphs.append(graph)
    prior=json.loads((HERE/'e5-trace-return-benchmark.json').read_text())
    prior_sha=hashlib.sha256((HERE/'e5-trace-return-benchmark.json').read_bytes()).hexdigest()
    result=dict(schema='mgrel05.e5-irregular-trace-extension',schema_version=1,
      status='SYNTHETIC_ANALYSIS_ONLY',no_campaign_data_read=True,
      estimator='source uniform: z^T S^t z/N; stationary weighted: z^T diag(pi) S^t z; both unbiased by Rademacher Hutchinson for their stated return functional',
      stationary_distribution='pi_i=degree_i/(2M)',trace_equivalence='S=D^(1/2) P D^(-1/2), so diag(S^t)=diag(P^t)',
      frozen_inputs=dict(scaling_sha256=hashlib.sha256(Path(scaling.__file__).read_bytes()).hexdigest(),times=scaling.TIMES.tolist(),
          same_mask='t>=8 and both exact return curves >=10/N',blas_threads=1),
      probes=dict(counts=NPROBES,seed=SEED,bootstrap_replicates=NBOOT),
      trees=tree_graphs,
      prior_regular_result=dict(artifact='e5-trace-return-benchmark.json',sha256=prior_sha,
          retained_walk_failure=prior.get('previous_walk_failure')),
      runtime_seconds=time.perf_counter()-start,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      limitations=['Binary trees are fixed synthetic controls; large exact references use automorphism-by-depth exact diagonal propagation, not a random graph approximation.',
        'Probe bootstrap intervals condition on each finite graph and are not familywise intervals.',
        'The common mask is deliberately shared between uniform and stationary return curves; tree cases with fewer than four points remain unresolved.',
        'This evaluates return estimators only; it does not replace source-uniform ball-volume or MSD estimation.'])
    OUT_JSON.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    with OUT_CSV.open('w',newline='') as f:
        fields=['graph','probes','time','exact_uniform_return','uniform_trace_mean','uniform_probe_se',
                'exact_stationary_return','stationary_trace_mean','stationary_probe_se','common_mask']
        w=csv.writer(f,lineterminator='\n');w.writerow(fields)
        for row in fixtures:w.writerow(row)
    md=['# Irregular graph trace-return extension (synthetic only)','','For a nonregular graph, `P=D^-1A` is similar to `S=D^-1/2 A D^-1/2`, so `diag(S^t)=diag(P^t)`. The uniform-source mean return is `trace(S^t)/N`; the stationary-weighted mean return is `trace(diag(pi) S^t)`, where `pi_i=d_i/(2M)`. Rademacher trace probes estimate both from the same sparse matvec sequence.','',
      'Exact references use complete binary-tree depth orbits: one representative source per depth, weighted by the exact number of vertices and by stationary mass. The common fit mask requires both exact return curves `>=10/N` at protocol times `t>=8`. Probe-bootstrap intervals are conditional on the fixture and are descriptive, not familywise.','',
      '| Graph | N | Exact uniform ds | Exact stationary ds | Probes | Uniform ds estimate / CI | 5% finite-reference mass | Uniform RMSE | ≤10% curve mass | Stationary ds estimate / CI | 5% finite-reference mass | Stationary RMSE | ≤10% curve mass | Matvecs | Seconds |','| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |']
    for g in tree_graphs:
        for r in g['results']:
            u=r['uniform_source'];s=r['stationary_weighted'];
            ui=u['ds_ci95_probe_bootstrap'];si=s['ds_ci95_probe_bootstrap']
            ul='unresolved' if ui is None else f"{u['ds_estimate']:.6g} [{ui[0]:.6g},{ui[1]:.6g}]"
            sl='unresolved' if si is None else f"{s['ds_estimate']:.6g} [{si[0]:.6g},{si[1]:.6g}]"
            ud='NA' if u['curve_relative_rmse'] is None else f"{u['curve_relative_rmse']:.4f}"
            sd='NA' if s['curve_relative_rmse'] is None else f"{s['curve_relative_rmse']:.4f}"
            md.append(f"| {g['name']} | {g['n']} | {g['exact_finite_window_ds_uniform']} | {g['exact_finite_window_ds_stationary']} | {r['probes']} | {ul} | {u['ds_bootstrap_within_5pct_of_exact_finite_window']} | {ud} | {u['curve_bootstrap_within_10pct']:.3f} | {sl} | {s['ds_bootstrap_within_5pct_of_exact_finite_window']} | {sd} | {s['curve_bootstrap_within_10pct']:.3f} | {r['matvecs']} | {r['elapsed_seconds']:.3f} |")
    md.extend(['','## Resolution and cost','','The 5% column measures agreement with the exact finite-window slope on the same mask; it is not a continuum-dimension test. Finite binary trees do not supply a power-law dimension ground truth. The 10% column is the fraction of probe-bootstrap curves with same-mask relative RMSE≤10%. The result JSON preserves both exact references, same-mask curves, probe standard errors and bootstrap uncertainty. Compare 32 vs 128 probes to see precision and roughly linear per-probe cost. The previous regular-cycle/torus return failure remains in its original artifacts and is hash-linked in the JSON.',''])
    OUT_MD.write_text('\n'.join(md))
    print(json.dumps(dict(json=str(OUT_JSON),csv=str(OUT_CSV),report=str(OUT_MD),runtime_seconds=result['runtime_seconds'],maxrss_kib=result['maxrss_kib'],
        trees=[dict(name=g['name'],times=g['common_times'],results=[dict(probes=r['probes'],seconds=r['elapsed_seconds'],uniform=r['uniform_source'],stationary=r['stationary_weighted']) for r in g['results']]) for g in tree_graphs]),indent=2))

if __name__=='__main__':main()
