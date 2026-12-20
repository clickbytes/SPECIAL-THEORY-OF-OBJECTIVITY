"""Sparse, local geometry and transport probes for MG-REL-05.

This module is callable by campaign.py. It uses no dense graph operators: ball
volumes use bounded BFS and random-walk return/MSD use sparse adjacency lists.
"""
from pathlib import Path
import hashlib, json, time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply, eigsh
import mechanisms as m
import runner

HERE=Path(__file__).resolve().parent
RADII=np.array([8,16,32,64,128,256],dtype=int)
TIMES=np.array([8,12,16,24,32,48,64,96,128,192,256,384,512],dtype=int)
SOURCES=32
WALKS=32
KAPPAS=(0.5,1.0,2.0)
DT_STEPS=(0.125,0.0625)
THRESHOLDS=(1e-3,1e-4,1e-5)
QUANTILES=(0.5,0.9,0.99)


def _laplacian(n, edges):
    """Sparse symmetric normalized Laplacian; isolated vertices are invalid."""
    e=np.asarray(edges,dtype=np.int64)
    a=sparse.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr()
    d=np.asarray(a.sum(axis=1)).ravel()
    if np.any(d<=0): raise ValueError('isolated vertex prevents normalized propagation')
    inv=sparse.diags(1/np.sqrt(d))
    return (sparse.eye(n,format='csr')-inv@a@inv).tocsr()


def _maximal_matching_map(n, edges):
    """Frozen lexicographic greedy maximal matching contraction."""
    mate=np.full(n,-1,dtype=int)
    for u,v in sorted((min(int(u),int(v)),max(int(u),int(v))) for u,v in edges):
        if mate[u]<0 and mate[v]<0: mate[u]=v;mate[v]=u
    labels=np.full(n,-1,dtype=int);k=0
    for u in range(n):
        if labels[u]>=0: continue
        labels[u]=k
        if mate[u]>=0: labels[mate[u]]=k
        k+=1
    return labels


def _ancestral_gadget_map(n, edges, root_vertices=2, gadget_size=4):
    """ID-block proxy; true birth ancestry is unavailable in current snapshots."""
    if n<root_vertices or gadget_size<1: raise ValueError('invalid gadget partition')
    return np.r_[np.zeros(root_vertices,dtype=int),1+np.arange(n-root_vertices)//gadget_size]


def _contract(n, edges, labels):
    """Simple quotient graph with loops removed and duplicate edges collapsed."""
    k=int(labels.max())+1; es=set()
    for u,v in edges:
        a,b=int(labels[u]),int(labels[v])
        if a!=b: es.add((min(a,b),max(a,b)))
    out=np.asarray(sorted(es),dtype=np.int64).reshape((-1,2))
    return k,out


def _source_vectors(n, edges):
    adj=_adjacency(n,edges)
    # Deterministic central/peripheral ranks by mean all-pairs graph distance.
    score=np.zeros(n)
    for s in range(n):
        dist={s:0};q=[s]
        for u in q:
            for v in adj[u]:
                if v not in dist:dist[v]=dist[u]+1;q.append(v)
        score[s]=np.mean(list(dist.values()))
    order=np.argsort(score,kind='stable'); mid=n//2
    indices={'uniform':np.arange(n),'central':order[:max(1,n//4)],'peripheral':order[-max(1,n//4):]}
    return {name:np.eye(n)[:,ix].mean(axis=1) for name,ix in indices.items()},score


def propagation(n, edges, times=(0.25,0.5,1.0,2.0), kappas=KAPPAS, dts=DT_STEPS):
    """Sparse normalized heat and leapfrog wave probes on a fixed graph."""
    L=_laplacian(n,edges); sources,rank=_source_vectors(n,edges)
    adj=_adjacency(n,edges); out={}
    for cls,x0 in sources.items():
        # Source mass is one; heat semigroup preserves it to sparse solver tolerance.
        heat=[]
        for t in times:
            x=expm_multiply(-float(t)*L,x0);heat.append(x)
        waves=[]
        for kappa in kappas:
            for dt in dts:
                x=x0.copy();v=np.zeros(n);acc=[]
                # Symmetric leapfrog, sampled on integral steps up to max time.
                steps=int(round(max(times)/dt)); target={int(round(t/dt)):t for t in times if abs(t/dt-round(t/dt))<1e-9}
                energy0=float(v@v+kappa*(x@(L@x)))
                for step in range(1,steps+1):
                    xnew=2*x-xprev-kappa*dt*dt*(L@x) if step>1 else x+dt*v-.5*kappa*dt*dt*(L@x)
                    v=(xnew-x)/dt;xprev,x=x,xnew
                    if step in target:
                        energy=float(v@v+kappa*(x@(L@x)))
                        acc.append((target[step],x.copy(),v.copy(),energy,energy0))
                waves.append((kappa,dt,acc))
        out[cls]=dict(source=x0,heat=heat,waves=waves,rank=rank)
    return out


def _radius_summary(adj, source, field):
    dist={int(source):0};q=[int(source)]
    for u in q:
        for v in adj[u]:
            if v not in dist:dist[v]=dist[u]+1;q.append(v)
    d=np.fromiter((dist[i] for i in range(len(adj))),dtype=int)
    energy=np.asarray(field,float)**2; total=energy.sum()
    if total<=0:return dict(quantile_radius={str(q):None for q in QUANTILES},threshold_radius={str(t):None for t in THRESHOLDS},tail_fraction={str(t):None for t in THRESHOLDS})
    order=np.argsort(d,kind='stable');cum=np.cumsum(energy[order])/total
    qr={str(q):int(d[order[min(np.searchsorted(cum,q),len(order)-1)]]) for q in QUANTILES}
    tr={str(t):(int(d[np.abs(field)>=t].max()) if np.any(np.abs(field)>=t) else None) for t in THRESHOLDS}
    tail={str(t):float(energy[np.abs(field)<t].sum()/total) for t in THRESHOLDS}
    return dict(quantile_radius=qr,threshold_radius=tr,tail_fraction=tail)


def _energy_density(adj,field,velocity,kappa):
    """Vertex-local quadratic wave energy whose sum equals v²+κ uᵀLu."""
    field=np.asarray(field,float);velocity=np.asarray(velocity,float)
    degree=np.asarray([len(x) for x in adj],dtype=float);scaled=field/np.sqrt(degree)
    density=velocity**2
    for u,neighbors in enumerate(adj):
        for v in neighbors:
            if u<v:
                contribution=float(kappa)*(scaled[u]-scaled[v])**2
                density[u]+=.5*contribution;density[v]+=.5*contribution
    return density


def _energy_radius_summary(adj,source,energy):
    dist=_distances(adj,int(source));order=np.argsort(dist,kind='stable')
    energy=np.asarray(energy,float);total=float(energy.sum())
    if total<=0:return {str(q):None for q in QUANTILES}
    cumulative=np.cumsum(energy[order])/total
    return {str(q):int(dist[order[min(np.searchsorted(cumulative,q),len(order)-1)]]) for q in QUANTILES}


def _transport_change(times, returns):
    """Best two-segment log-log fit, minimum 4 points per segment vs one line."""
    x=np.asarray(times,float);y=np.asarray(returns,float);good=(x>0)&(y>0)&np.isfinite(y);x=x[good];y=y[good]
    if len(x)<8:return dict(status='UNRESOLVED',reason='need >=8 positive return points')
    X=np.log(x);Y=np.log(y)
    def fit(ix):
        c=np.polyfit(X[ix],Y[ix],1);return float(np.sum((Y[ix]-np.polyval(c,X[ix]))**2)),c
    one,c=fit(np.arange(len(x)));best=None
    for cut in range(4,len(x)-3):
        l,cl=fit(np.arange(cut));r,cr=fit(np.arange(cut,len(x)));score=l+r
        if best is None or score<best[0]:best=(score,cut,cl,cr)
    # BIC-like penalty prevents gratuitous breakpoint selection.
    improve=one-best[0]; penalty=2*np.log(len(x))*np.var(Y)
    return dict(status='CHANGEPOINT' if improve>penalty else 'NO_RESOLVED_CHANGEPOINT',one_segment_sse=one,two_segment_sse=best[0],cut_time=float(x[best[1]-1]),slopes=[float(best[2][0]),float(best[3][0])],criterion_improvement=float(improve-penalty))


def _relaxation(n, edges):
    L=_laplacian(n,edges)
    if n<=2:return dict(status='UNRESOLVED',reason='no positive nonzero spectral gap on tiny control')
    try: vals=eigsh(L,k=2,which='SM',return_eigenvectors=False,tol=1e-8,maxiter=max(1000,10*n))
    except Exception as exc:return dict(status='FAILED',error=repr(exc))
    gap=float(np.sort(vals)[1])
    return dict(status='COMPUTED',gap=gap,relaxation_time=(1/gap if gap>0 else None),operator='symmetric normalized Laplacian')


def result_path(task,g,tag):
    return runner.task_folder(task)/f"g{g}-probe-{tag}.json"


def _atomic(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def _slope(x,y,window, expected=None, margin=.05):
    x=np.asarray(x,float); y=np.asarray(y,float); mask=np.asarray(window,bool)&np.isfinite(y)&(y>0)
    if int(mask.sum())<4:
        return dict(status='UNRESOLVED',reason='fewer than four prespecified valid points',points=int(mask.sum()),window=x[mask].tolist())
    xx=np.log(x[mask]); yy=np.log(y[mask]); coef,cov=np.polyfit(xx,yy,1,cov=True)
    residual=yy-np.polyval(coef,xx); se=float(np.sqrt(cov[0,0]))
    status='NOT_IDENTIFIABLE'
    if expected is not None:
        status='SUPPORTED' if abs(coef[0]/expected-1)<=margin else 'REJECTED'
    return dict(status=status,exponent=float(coef[0]),standard_error=se,ci95=[float(coef[0]-1.96*se),float(coef[0]+1.96*se)],points=int(mask.sum()),window=x[mask].tolist(),log_rmse=float(np.sqrt(np.mean(residual**2))))


def _rng(task,g,tag):
    words=[20261222,task.family,task.history,task.root,task.q,task.a,task.b,g,0 if tag=='base' else 1]
    return np.random.default_rng(np.random.SeedSequence(words))


def _graph(task,g,tag):
    growth_path=runner.growth_row_path(task,g)
    row=json.loads(growth_path.read_text())
    snap=growth_path.with_suffix('.npz')
    with np.load(snap) as d: n=int(d['n']); edges=np.asarray(d['edges'],dtype=np.int64)
    if row['graph_sha256'] != m.mg4.run.hash_edges(edges): raise ValueError('growth graph hash mismatch')
    if tag=='10':
        p=runner.cheap_path(task,g,'10'); pr=json.loads(p.read_text())
        if pr['status']!='COMPUTED': raise ValueError('10% degree-preserving reference unavailable')
        with np.load(p.with_suffix('.npz')) as d: n2=int(d['n']); edges=np.asarray(d['edges'],dtype=np.int64)
        if n2!=n or pr['graph_sha256']!=m.mg4.run.hash_edges(edges): raise ValueError('perturbed graph provenance mismatch')
        row=pr
    return n,edges,row


def _adjacency(n,edges):
    a=[[] for _ in range(n)]
    for u,v in edges:
        a[int(u)].append(int(v));a[int(v)].append(int(u))
    if any(not x for x in a): raise ValueError('isolated vertex prevents normalized walk probe')
    return a


def _ball_counts(adj,sources,radii):
    counts=np.zeros(len(radii),float)
    for source in sources:
        dist={int(source):0};front=[int(source)]
        while front:
            u=front.pop(0)
            if dist[u]>=int(max(radii)): continue
            for v in adj[u]:
                if v not in dist:dist[v]=dist[u]+1;front.append(v)
        values=np.fromiter(dist.values(),dtype=int)
        counts += np.array([(values<=int(r)).sum() for r in radii],float)
    return counts/len(sources)


def _distances(adj,source):
    dist=np.full(len(adj),-1,dtype=np.int32);dist[int(source)]=0;q=[int(source)]
    for u in q:
        for v in adj[u]:
            if dist[v]<0:dist[v]=dist[u]+1;q.append(v)
    if np.any(dist<0):raise ValueError('walk probe requires a connected graph')
    return dist


def _walk(adj,sources,rng,walks=WALKS,times=TIMES):
    """Estimate return and endpoint geodesic MSD from actual random walks."""
    n=len(adj);times=np.asarray(times,dtype=int);accum_ret=np.zeros(len(times));accum_msd=np.zeros(len(times));accum_msd2=np.zeros(len(times));max_t=int(times[-1])
    checkpoints={int(t):i for i,t in enumerate(times)}
    for s in sources:
        dist=_distances(adj,int(s))
        for _ in range(walks):
            pos=int(s)
            for t in range(1,max_t+1):
                nei=adj[pos];pos=nei[int(rng.integers(len(nei)))]
                if t in checkpoints:
                    idx=checkpoints[t];d=float(dist[pos]);accum_ret[idx]+=(pos==s);accum_msd[idx]+=d*d;accum_msd2[idx]+=d**4
    denom=len(sources)*walks;ret=accum_ret/denom;msd=accum_msd/denom
    ret_se=np.sqrt(ret*(1-ret)/denom)
    msd_se=np.sqrt(np.maximum(0,accum_msd2/denom-msd**2)/denom)
    return ret,msd,ret_se,msd_se


def _sampled_distance_scale(adj,sources):
    distances=np.concatenate([_distances(adj,int(s)) for s in sources])
    return float(np.quantile(distances,.9))


def job(task,g,tag):
    start=time.monotonic(); path=result_path(task,g,tag)
    n,edges,source=_graph(task,g,tag); adj=_adjacency(n,edges)
    rng=_rng(task,g,tag)
    # Deterministic, label-independent source sample; exact on small graphs.
    sources=np.arange(n,dtype=int) if n<=SOURCES else np.sort(rng.choice(n,SOURCES,replace=False))
    volumes=_ball_counts(adj,sources,RADII)
    ret,msd_values,ret_se,msd_se=_walk(adj,sources,rng)
    degree=np.asarray([len(x) for x in adj],dtype=float)
    stationary_sources=rng.choice(n,size=len(sources),replace=True,p=degree/degree.sum())
    stationary_ret,stationary_msd,stationary_ret_se,stationary_msd_se=_walk(adj,stationary_sources,rng)
    distance_scale=_sampled_distance_scale(adj,sources)
    # Return probability is the walk estimate, with binomial Monte Carlo SE.
    volfit=_slope(RADII,volumes,(volumes<=n/10)&(RADII>=8),expected=None)
    retfit=_slope(TIMES,ret,(ret>=10/n),expected=None)
    msdfit=_slope(TIMES,msd_values,(msd_values<=.1*(distance_scale**2)),expected=None)
    # dH is a dimension estimate; ds/dw are independently estimated from walk observables.
    def dimension(factor,fit):
        if fit.get('exponent') is None:return dict(fit=fit,estimate=None,status=fit['status'])
        val=factor/fit['exponent'] if factor!=0 else fit['exponent']
        return dict(fit=fit,estimate=float(val),status='NOT_IDENTIFIABLE')
    dh=dict(fit=volfit,estimate=volfit.get('exponent'),status='NOT_IDENTIFIABLE' if volfit.get('exponent') is not None else volfit['status'])
    ds=dimension(0,retfit)
    if ds['estimate'] is not None: ds['estimate']=-2*retfit['exponent']
    dw=dimension(2,msdfit)
    # E6 partitions are reported separately from the legacy geometry fits.
    mm=_maximal_matching_map(n,edges); an=_ancestral_gadget_map(n,edges)
    mmn,mme=_contract(n,edges,mm); ann,ane=_contract(n,edges,an)
    extended=propagation(n,edges)
    prop_summary={}
    degrees=np.asarray([len(x) for x in adj],float);sqrt_degree=np.sqrt(degrees)
    for cls,pr in extended.items():
        h=[]; source_vertex=int(np.argmax(pr['source']))
        for t,x in zip((.25,.5,1.,2.),pr['heat']):
            h.append(dict(time=t,ordinary_sum=float(x.sum()),degree_weighted_mass=float(sqrt_degree@x),radius=_radius_summary(adj,source_vertex,x),l2=float(np.linalg.norm(x)),field=x.tolist()))
        w=[]
        for kappa,dt,acc in pr['waves']:
            rows=[]
            for t,x,v,e,e0 in acc:
                local_energy=_energy_density(adj,x,v,kappa)
                amplitude=_radius_summary(adj,source_vertex,x)
                rows.append(dict(time=t,energy=e,energy0=e0,
                                 relative_energy_residual=float(abs(e-e0)/max(abs(e0),1e-14)),
                                 energy_quantile_radius=_energy_radius_summary(adj,source_vertex,local_energy),
                                 amplitude_threshold_radius=amplitude['threshold_radius'],
                                 amplitude_tail_fraction=amplitude['tail_fraction'],
                                 local_energy_density=local_energy.tolist(),field=x.tolist(),velocity=v.tolist()))
            w.append(dict(kappa=kappa,dt=dt,rows=rows))
        wave_err=[]
        for kappa in KAPPAS:
            coarse=next(z for z in w if z['kappa']==kappa and z['dt']==DT_STEPS[0])['rows']
            fine=next(z for z in w if z['kappa']==kappa and z['dt']==DT_STEPS[1])['rows']
            for a,b in zip(coarse,fine):
                wave_err.append(dict(kappa=kappa,time=a['time'],dt_coarse=DT_STEPS[0],dt_fine=DT_STEPS[1],relative_l2_difference=float(np.linalg.norm(np.asarray(a['field'])-np.asarray(b['field']))/max(np.linalg.norm(np.asarray(b['field'])),1e-14))))
        prop_summary[cls]=dict(source_vertex=source_vertex,heat=h,wave=w,dt_halving=wave_err,source_rank_mean_distance=float(np.mean(pr['rank'])))
    record=dict(status='COMPUTED',task=task.as_dict(),generation=g,tag=tag,source_graph_sha256=source['graph_sha256'],snapshot_sha256=m.mg4.run.hash_file((runner.cheap_path(task,g,'10').with_suffix('.npz') if tag=='10' else runner.growth_row_path(task,g).with_suffix('.npz'))),
      operator='simple undirected unweighted graph; discrete-time degree-normalized random walk P(u,v)=1/deg(u); source-uniform, no dense matrix',normalization='return fraction over source×walks; source-uniform graph-distance squared displacement',
      n=n,m=int(len(edges)),sources=int(len(sources)),source_rule='all vertices when N<=32; otherwise 32 uniform vertices from task/g/tag keyed SeedSequence',seed_words=[20261222,task.family,task.history,task.root,task.q,task.a,task.b,g,0 if tag=='base' else 1],
      radii=RADII.tolist(),ball_volume=volumes.tolist(),times=TIMES.tolist(),return_probability=ret.tolist(),return_mc_se=ret_se.tolist(),msd_graph_distance=msd_values.tolist(),msd_mc_se=msd_se.tolist(),sampled_effective_diameter_q90=distance_scale,
      stationary_weighted=dict(source_measure='degree/sum(degree)',source_sample=stationary_sources.tolist(),return_probability=stationary_ret.tolist(),return_mc_se=stationary_ret_se.tolist(),msd_graph_distance=stationary_msd.tolist(),msd_mc_se=stationary_msd_se.tolist()),fits=dict(dH=dh,ds=ds,dw=dw),errors=dict(return_walks=WALKS,source_sample=int(len(sources)),bfs_cutoff=int(TIMES[-1])),
      coarse_graining=dict(maximal_matching=dict(rule='lexicographic greedy maximal matching; collapse matched pairs; simple quotient',vertices=mmn,edges=int(len(mme)),mapping=mm.tolist()),ancestral_birth_gadget=dict(rule='snapshot vertex IDs: root IDs 0-1 then contiguous blocks of 4; proxy only; true birth-parent metadata absent',vertices=ann,edges=int(len(ane)),mapping=an.tolist(),status='PROXY_NOT_ANCESTRAL')),
      E6=dict(tag_correlation_length=dict(status='BLOCKED',reason='snapshots contain no vertex/edge tag field; only aggregate D_count'),transport_crossover=_transport_change(TIMES,ret),relaxation=_relaxation(n,edges),
        coarse_graining=dict(maximal_matching=dict(vertices=mmn,edges=int(len(mme))),ancestral_birth_gadget=dict(vertices=ann,edges=int(len(ane)),status='PROXY_NOT_ANCESTRAL'))),
      propagation=dict(operator='symmetric normalized L=I-D^-1/2 A D^-1/2; no dense graph operator',time_basis='probe time; distinct from growth generation and integrator dt',kappa=list(KAPPAS),dt=list(DT_STEPS),thresholds=list(THRESHOLDS),mass_quantiles=list(QUANTILES),sources=prop_summary,checks='degree-weighted heat mass; wave quadratic energy residual and dt-halving field difference recorded'),
      checks=dict(edge_count=int(len(edges)),all_degrees_positive=True,connected=True),elapsed_seconds=time.monotonic()-start,
      software_sha256={p.name:hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in (Path(__file__),Path(runner.__file__),Path(m.__file__))})
    _atomic(path,record);return dict(status='COMPUTED',result=str(path),fits=record['fits'],seconds=record['elapsed_seconds'])
