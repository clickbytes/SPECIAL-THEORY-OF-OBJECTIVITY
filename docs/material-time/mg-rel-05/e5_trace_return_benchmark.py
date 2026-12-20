"""Analysis-only deterministic trace-probing return estimator benchmark."""
from __future__ import annotations
import csv,hashlib,json,time,resource
from pathlib import Path
import numpy as np
from scipy import sparse
import scaling
import e5_stochastic_resolution as prior

HERE=Path(__file__).resolve().parent
OUT_JSON=HERE/"e5-trace-return-benchmark.json"
OUT_CSV=HERE/"e5-trace-return-raw.csv"
OUT_MD=HERE/"E5-TRACE-RETURN-BENCHMARK.md"
NPROBES=(32,128)
NBOOT=2000
SEED=20261231


def normalized_adjacency(n,edges):
    e=np.asarray(edges,dtype=np.int64)
    a=sparse.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr()
    degree=np.asarray(a.sum(axis=1)).ravel()
    inv=sparse.diags(1/np.sqrt(degree))
    return (inv@a@inv).tocsr()


def trace_probe_curves(S,times,n,nprobes,seed):
    rng=np.random.default_rng(np.random.SeedSequence([seed,n]))
    probes=rng.choice(np.array([-1.,1.]),size=(nprobes,n))
    values=np.empty((nprobes,len(times)),float); wanted={int(t):i for i,t in enumerate(times)}
    start=time.perf_counter()
    for i,z in enumerate(probes):
        x=z.copy()
        for t in range(1,int(max(times))+1):
            x=S@x
            idx=wanted.get(t)
            if idx is not None:values[i,idx]=float(z@x/n)
    return values,time.perf_counter()-start


def slope_ds(curve,mask):
    if np.any(~np.isfinite(curve[mask])) or np.any(curve[mask]<=0):return None,"NONPOSITIVE_OR_NONFINITE_TRACE_ESTIMATE"
    fit=scaling._slope(scaling.TIMES,curve,mask)
    if fit.get('exponent') is None:return None,fit['status']
    return -2*float(fit['exponent']),fit['status']


def summarize_probes(values,exact,mask,target):
    mean=values.mean(axis=0);estimate,status=slope_ds(mean,mask)
    rng=np.random.default_rng(np.random.SeedSequence([SEED,values.shape[0],len(exact)]))
    idx=rng.integers(0,values.shape[0],size=(NBOOT,values.shape[0]))
    estimates=[];curve_errors=[]
    for sample in idx:
        curve=values[sample].mean(axis=0)
        ds,_=slope_ds(curve,mask)
        if ds is not None:estimates.append(ds)
        curve_errors.append(float(np.sqrt(np.mean(((curve[mask]-exact[mask])/exact[mask])**2))))
    estimates=np.asarray(estimates,float);curve_errors=np.asarray(curve_errors,float)
    return dict(mean_curve=mean.tolist(),ds_estimate=estimate,ds_status=status,
        ds_target=target,ds_relative_error=(None if estimate is None else estimate/target-1),
        ds_bootstrap_valid=int(len(estimates)),ds_bootstrap_ci95=(np.quantile(estimates,[.025,.975]).tolist() if len(estimates) else None),
        ds_bootstrap_within_5pct=(float(np.mean(np.abs(estimates/target-1)<=.05)) if len(estimates) else None),
        return_relative_rmse=float(np.sqrt(np.mean(((mean[mask]-exact[mask])/exact[mask])**2))),
        return_rmse_bootstrap_ci95=np.quantile(curve_errors,[.025,.975]).tolist(),
        return_bootstrap_within_10pct=float(np.mean(curve_errors<=.10)),
        probe_mc_standard_error=(values.std(axis=0,ddof=1)/np.sqrt(values.shape[0])).tolist(),
        bootstrap_replicates=NBOOT)


def benchmark_graph(name,n,edges,kind,param):
    S=normalized_adjacency(n,edges)
    exact,exact_msd=(prior.exact_cycle(param,scaling.TIMES) if kind=='cycle'
                     else prior.exact_torus(param,scaling.TIMES))
    mask=exact>=10/n
    target=1. if kind=='cycle' else 2.
    exact_finite_ds,exact_finite_status=slope_ds(exact,mask)
    output=[];probe_payload={};times={}
    for k in NPROBES:
        values,elapsed=trace_probe_curves(S,scaling.TIMES,n,k,SEED+(0 if kind=='cycle' else 1))
        probe_payload[str(k)]=values.tolist();times[str(k)]=elapsed
        summary=summarize_probes(values,exact,mask,target)
        output.append(dict(nprobes=k,estimated_matvecs=k*int(max(scaling.TIMES)),elapsed_seconds=times[str(k)],**summary))
    return dict(name=name,kind=kind,n=n,m=int(S.nnz),target_ds=target,
        exact_finite_window_ds=exact_finite_ds,exact_finite_window_ds_status=exact_finite_status,
        exact_return=exact.tolist(),exact_msd=exact_msd.tolist(),times=scaling.TIMES.tolist(),
        fit_mask=mask.tolist(),fit_times=scaling.TIMES[mask].tolist(),results=output,raw_probe_curves=probe_payload)


def main():
    overall=time.perf_counter()
    graphs=[benchmark_graph('cycle_N4096',*prior.cycle(4096),'cycle',4096),
            benchmark_graph('torus_128x128',*prior.torus(128),'torus',128),
            benchmark_graph('torus_256x256',*prior.torus(256),'torus',256)]
    old=json.loads((HERE/'e5-stochastic-resolution.json').read_text())
    old_hash=hashlib.sha256((HERE/'e5-stochastic-resolution.json').read_bytes()).hexdigest()
    previous={}
    for name in ('cycle_N4096','torus_512x512'):
        item=old['summary'][name]
        previous[name]={k:item[k] for k in ('ds','return_relative_rmse','replicates_within_5pct','curve_replicates_within_10pct')}
    result=dict(schema='mgrel05.e5-trace-return-benchmark',schema_version=1,
      status='SYNTHETIC_ANALYSIS_ONLY',no_campaign_data_read=True,
      estimator='Rademacher Hutchinson trace estimator: each probe z has entries ±1 and estimates source-uniform return as z^T S^t z / N; S=D^-1/2 A D^-1/2 is similar to row-normalized P, so trace(S^t)=trace(P^t).',
      frozen_inputs=dict(scaling_sha256=hashlib.sha256(Path(scaling.__file__).read_bytes()).hexdigest(),
         slope_helper='scaling._slope',times=scaling.TIMES.tolist(),return_window='exact P(t)>=10/N',
         blas_threads=1),probes=dict(counts=NPROBES,seed=SEED,bootstrap_replicates=NBOOT),
      graphs=graphs,previous_walk_failure=dict(source_artifact='e5-stochastic-resolution.json',sha256=old_hash,summary=previous),
      runtime_seconds=time.perf_counter()-overall,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      limitations=['Trace estimate is unbiased for source-uniform mean return, not per-vertex return values.',
        'Probe bootstrap intervals condition on the synthetic graph and approximate Monte Carlo uncertainty; eight probe-bootstrap sample count results are not a formal familywise interval.',
        'No held-out global-prefactor rule-transfer curve test is included.',
        'This approach costs one sparse operator matvec per probe per step; cost grows linearly in probe count, time horizon and edge count.'])
    OUT_JSON.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    with OUT_CSV.open('w',newline='') as f:
        fields=['graph','n','m','probes','time','exact_return','trace_mean','probe_se','relative_error','fit_point']
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader()
        for graph in graphs:
            for k,curves in graph['raw_probe_curves'].items():
                values=np.asarray(curves,float);mean=values.mean(axis=0);se=values.std(axis=0,ddof=1)/np.sqrt(int(k))
                for t,exact,est,err,mask in zip(graph['times'],graph['exact_return'],mean,se,graph['fit_mask']):
                    w.writerow(dict(graph=graph['name'],n=graph['n'],m=graph['m'],probes=k,time=t,
                        exact_return=exact,trace_mean=est,probe_se=err,relative_error=est/exact-1,fit_point=mask))
    md=['# Synthetic trace-probe return estimator benchmark','',
        'This is an analysis-only alternative to sampled walk endpoints. For symmetric normalized adjacency `S=D^-1/2 A D^-1/2`, Hutchinson’s estimator `zᵀSᵗz/N` is unbiased for `trace(Sᵗ)/N`, which equals the source-uniform return mean of the row-normalized walk matrix. It uses sparse matvecs and the frozen spectral return window `t>=8, P>=10/N`.', '',
        'Eight-source history/bootstrap uncertainty is not used. Instead, probe-level bootstrap resampling estimates Monte Carlo precision conditional on each exact synthetic graph. Tests cover 32 and 128 Rademacher probes; no campaign files or outcomes were read.']
    md.extend(['','| Graph | Exact finite-window ds | Probes | ds mean | 95% probe-bootstrap interval | Bootstrap mass within 5% | Return relative RMSE | Bootstrap mass RMSE≤10% | Matvecs | Seconds |','| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |'])
    for graph in graphs:
        for r in graph['results']:
            ci=r['ds_bootstrap_ci95'];md.append(f"| {graph['name']} | {graph['exact_finite_window_ds']:.6g} | {r['nprobes']} | {r['ds_estimate']:.6g} | [{ci[0]:.6g}, {ci[1]:.6g}] | {r['ds_bootstrap_within_5pct']:.3f} | {r['return_relative_rmse']:.4f} | {r['return_bootstrap_within_10pct']:.3f} | {r['estimated_matvecs']} | {r['elapsed_seconds']:.3f} |")
    md.extend(['','## Comparison with the retained walk-estimator failure','','The previous `scaling._walk` benchmark remains unchanged and is archived in `e5-stochastic-resolution.json`. Its 32×32 endpoint sampling had cycle return relative RMSE mean .1078 with 4/8 replicates below 10%, and torus512 return RMSE mean .3466 with 0/8 below 10%. The new trace estimator should be judged by its probe-bootstrap interval and cost tables above; it estimates source-average return directly and does not replace source-uniform MSD or ball-volume measurements.','',
      'The estimator is exact in expectation; precision depends on probe count and graph structure. This synthetic result can support a separate calibration method proposal only. The runtime estimator and all thresholds remain unchanged.',''])
    OUT_MD.write_text('\n'.join(md))
    print(json.dumps(dict(json=str(OUT_JSON),csv=str(OUT_CSV),report=str(OUT_MD),
        runtime_seconds=result['runtime_seconds'],
        maxrss_kib=result['maxrss_kib'],
        graphs=[(g['name'],[(r['nprobes'],r['elapsed_seconds'],r['ds_estimate'],r['ds_bootstrap_ci95'],r['return_relative_rmse']) for r in g['results']]) for g in graphs]),indent=2))

if __name__=='__main__':main()
