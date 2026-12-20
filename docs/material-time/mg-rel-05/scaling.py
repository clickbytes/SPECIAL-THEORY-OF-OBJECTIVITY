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


def _event_parent_tree(arrays, n_edges):
    """Recover event parentage from recorded event-edge slots; no guessed parents."""
    indices=np.asarray(arrays['event_edges'],dtype=int); events=len(indices)
    initial=n_edges-5*events
    if initial<1: raise ValueError('event count incompatible with snapshot edge count')
    slots=np.zeros(initial,dtype=np.int64); parents=np.zeros(events+1,dtype=np.int64)
    for t,index in enumerate(indices,1):
        if index<0 or index>=len(slots): raise ValueError('event edge index outside replay slot list')
        parents[t]=slots[index]
        slots[index]=slots[-1]; slots=slots[:-1]
        slots=np.r_[slots,np.full(6,t,dtype=np.int64)]
    if len(slots)!=n_edges: raise ValueError('replayed event slot count mismatch')
    return parents


def _genealogy_distance(a,b,parents):
    def chain(x):
        out={}; d=0
        while True:
            out[int(x)]=d
            if x==0: break
            x=int(parents[int(x)]);d+=1
        return out
    ca=chain(a);cb=chain(b);common=set(ca)&set(cb)
    if not common: return None
    lca=min(common,key=lambda x:ca[x]+cb[x])
    return ca[lca]+cb[lca]


def _tag_geometry_correlation(n,edges,tags,seed=0,sources=32,max_pairs=128,max_radius=10):
    """Sample edge-tag correlations by exact line-graph distance with bounded BFS."""
    tags=np.asarray(tags,dtype=float); spins=2*tags-1; var=float(np.var(spins))
    if var<=0: return dict(status='ZERO_VARIANCE',variance=var,correlation=[],length=None,length_status='UNRESOLVED')
    incident=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges): incident[int(u)].append(i);incident[int(v)].append(i)
    rng=np.random.default_rng(seed); roots=np.sort(rng.choice(len(edges),min(sources,len(edges)),replace=False)); bins=[[] for _ in range(max_radius+1)]
    for root in roots:
        dist={int(root):0}; queue=[int(root)]
        for u in queue:
            d=dist[u]
            if d>=max_radius: continue
            a,b=edges[u]
            for vtx in (int(a),int(b)):
                for v in incident[vtx]:
                    if v not in dist: dist[v]=d+1;queue.append(v)
        grouped={}
        for j,d in dist.items():
            if d<=max_radius: grouped.setdefault(d,[]).append(j)
        for d,js in grouped.items():
            if d==0: continue
            if len(js)>max_pairs: js=rng.choice(js,max_pairs,replace=False)
            bins[d].extend((spins[root]*spins[j]).tolist() if isinstance(spins[root]*spins[j],np.ndarray) else [float(spins[root]*spins[j])])
    corr=[dict(distance=d,n=len(v),value=float(np.mean(v)-np.mean(spins)**2) / var if v else None) for d,v in enumerate(bins)]
    length=None; status='CENSORED'
    for i,row in enumerate(corr[1:],1):
        if row['value'] is not None and row['value']<=0: length=float(i);status='FIRST_NONPOSITIVE';break
    if length is None:
        for i,row in enumerate(corr[1:],1):
            if row['value'] is not None and row['value']<=np.exp(-1): length=float(i);status='E_FOLD';break
    return dict(status='COMPUTED',variance=var,correlation=corr,length=length,length_status=status,source_edges=roots.tolist())


def _ancestry_summary(n,edges,arrays,seed=0,pairs=256,task=None):
    birth=np.asarray(arrays['vertex_birth'],dtype=int); events=np.asarray(arrays['events']);
    if birth.shape!=(n,): raise ValueError('vertex birth alignment mismatch')
    labels=np.unique(birth,return_inverse=True)[1]
    gn,ge=_contract(n,edges,labels)
    parents=None
    if task is not None and 'event_parent_edges' in arrays:
        replay=replay_event_snapshots(task,arrays,checkpoints=[])
        if replay and 'event_parent_events' in replay[0]: parents=np.asarray([0]+replay[0]['event_parent_events'],dtype=np.int64)
    if parents is None: parents=_event_parent_tree(arrays,len(edges))
    rng=np.random.default_rng(seed); count=min(pairs,n*(n-1)//2)
    if n<2: chosen=[]
    else: chosen=[(int(a),int(b)) for a,b in zip(rng.integers(n,size=count),rng.integers(n,size=count)) if a!=b]
    distances=[_genealogy_distance(birth[a],birth[b],parents) for a,b in chosen]
    distances=[d for d in distances if d is not None]
    return dict(status='COMPUTED',birth_gadget=dict(groups=int(gn),vertices=n,edges=int(len(ge)),rule='vertices grouped by exact recorded vertex_birth event; root vertices share birth 0'),
        genealogy=dict(metric='event-tree distance between recorded vertex_birth event IDs; parent events recovered from recorded event_edges slot replay',
          sampled_pairs=len(distances),mean_distance=float(np.mean(distances)) if distances else None,
          q50=float(np.quantile(distances,.5)) if distances else None,q90=float(np.quantile(distances,.9)) if distances else None,
          sampled_vertex_pairs=chosen))


def _growing_transfer_contract(metadata):
    """Freeze generation checkpoints and distinguish available event replay from cost."""
    event=int(metadata.get('event_index',0))
    return dict(status='EVENT_REPLAY_AVAILABLE_COST_GATED',reason='stable parent endpoints, event tags and grammar permit exact reconstruction; full event-level propagation is not released because it requires a sparse solve after every event',
        checkpoints=[dict(kind='generation_snapshot',event_index=event,n=int(metadata['n']),M=int(metadata['M']))],
        state_transfer='copy field on surviving old vertex IDs; initialize newborn vertex field to zero at each generation snapshot',
        operator_jump_energy='record separately from between-snapshot numerical residual when a verified next snapshot is available',
        growth_event_time='event_index is a growth count, not probe time',event_replay='reconstruct each graph by replacing the recorded oriented parent endpoint with the recorded child tag using the frozen grammar')


def _heat_mass(n,edges,x):
    adj=_adjacency(n,edges);degree=np.asarray([len(row) for row in adj],float)
    return float(np.sqrt(degree)@x)


def _wave_energy(n,edges,x,v,kappa):
    L=_laplacian(n,edges);return float(v@v+kappa*(x@(L@x)))


def _advance_heat(n,edges,x,dt):
    return expm_multiply(-float(dt)*_laplacian(n,edges),x)


def _advance_wave(n,edges,x,v,dt,kappa,duration=1.0):
    """Leapfrog to one frozen event interval; returns local energy residual."""
    if duration<=0: raise ValueError('wave duration must be positive')
    L=_laplacian(n,edges); steps=max(1,int(np.ceil(float(duration)/float(dt)))); h=float(duration)/steps
    e0=float(v@v+kappa*(x@(L@x))); u=x.copy(); vh=v-.5*h*kappa*(L@u)
    for _ in range(steps):
        u=u+h*vh;vh=vh-h*kappa*(L@u)
    vel=vh+.5*h*kappa*(L@u)
    return u,vel,dict(energy0=e0,energy1=float(vel@vel+kappa*(u@(L@u))),steps=steps)


def growing_generation_probe(snapshots, source=0, interval=1.0, kappa=1.0, dt=.0625,event_indices=None):
    """Evolve heat/wave across consecutive verified generation snapshots.

    New vertex IDs receive zero field and zero velocity. Every snapshot boundary
    records the operator-jump mass/energy separately from fixed-operator residual.
    """
    if len(snapshots)<2: return dict(status='UNRESOLVED',reason='need consecutive snapshots')
    n0,e0=snapshots[0]; heat=np.zeros(n0);wave=np.zeros(n0);velocity=np.zeros(n0)
    if source<0 or source>=n0: raise ValueError('source outside initial snapshot')
    heat[source]=wave[source]=1.
    rows=[];event_indices=[None]*len(snapshots) if event_indices is None else list(event_indices)
    for index,(n,edges) in enumerate(snapshots):
        if index:
            oldn,oldedges=snapshots[index-1]
            if n<oldn: raise ValueError('growing probe requires nondecreasing vertex count')
            hp=np.pad(heat,(0,n-oldn));wp=np.pad(wave,(0,n-oldn));vp=np.pad(velocity,(0,n-oldn))
            mass_before=_heat_mass(oldn,oldedges,heat);mass_after=_heat_mass(n,edges,hp)
            energy_before=_wave_energy(oldn,oldedges,wave,velocity,kappa);energy_after=_wave_energy(n,edges,wp,vp,kappa)
            heat,wave,velocity=hp,wp,vp
            heat=_advance_heat(n,edges,heat,interval)
            wave,velocity,wcheck=_advance_wave(n,edges,wave,velocity,dt,kappa,interval)
            rows.append(dict(snapshot=index,n=n,M=len(edges),probe_time=float(index*interval),event_index=event_indices[index],
                heat_mass_jump=float(mass_after-mass_before),heat_mass_after_evolve=_heat_mass(n,edges,heat),
                heat_fixed_operator_mass_residual=float(_heat_mass(n,edges,heat)-mass_after),
                wave_energy_jump=float(energy_after-energy_before),wave_energy_after_jump=energy_after,
                wave_fixed_operator=dict(**wcheck,relative_energy_residual=abs(wcheck['energy1']-wcheck['energy0'])/max(abs(wcheck['energy0']),1e-14))))
        else:
            rows.append(dict(snapshot=0,n=n,M=len(edges),probe_time=0.,event_index=event_indices[0],
                heat_mass_jump=0.,heat_mass_after_evolve=_heat_mass(n,edges,heat),wave_energy_jump=0.,wave_energy_after_jump=_wave_energy(n,edges,wave,velocity,kappa)))
    return dict(status='COMPUTED',time_basis='one fixed probe-time interval per generation snapshot; growth event index is metadata only',
        transfer='preserve old vertex IDs; zero field and velocity on newborn IDs',kappa=kappa,dt=dt,rows=rows)


def _grammar_for_task(task):
    name='A' if task.grammar=='TD' else task.grammar
    definitions=json.loads((HERE/'models.json').read_text())['grammars'][name]
    return m.Grammar(name,tuple(tuple(e) for e in definitions['T']),tuple(tuple(e) for e in definitions['D']))


def replay_event_snapshots(task,arrays,checkpoints=None):
    """Replay exact event endpoints/tags into intermediate graphs for controls."""
    events=np.asarray(arrays['events'],dtype=np.uint8); endpoints=np.asarray(arrays['event_parent_edges'],dtype=int)
    parent_tags=np.asarray(arrays['event_parent_tags'],dtype=int)
    if endpoints.shape!=(len(events),2) or parent_tags.shape!=(len(events),): raise ValueError('incomplete stable event parent metadata')
    graph=m.TrackedGraph(task.root,_grammar_for_task(task),task.initial_graph)
    edge_index={tuple(sorted(e)):i for i,e in enumerate(graph.edges)}
    want=set(range(1,len(events)+1)) if checkpoints is None else set(int(x) for x in checkpoints)
    out=[]; parent_events=[]
    for t,(edge,tag,birth) in enumerate(zip(endpoints,parent_tags,events),1):
        canonical=tuple(sorted(map(int,edge)))
        ix=edge_index.get(canonical)
        if ix is None: raise ValueError(f'event {t} parent endpoint not present in replay graph')
        actual=graph.edges[ix]
        if int(graph.tags[actual])!=int(tag): raise ValueError(f'event {t} parent tag mismatch')
        parent_events.append(int(graph.edge_birth[actual]))
        old_count=len(graph.edges);last_key=tuple(sorted(graph.edges[-1]))
        if ix!=old_count-1: edge_index[last_key]=ix
        del edge_index[canonical]
        graph.replace(ix,int(birth))
        for j in range(old_count-1,len(graph.edges)): edge_index[tuple(sorted(graph.edges[j]))]=j
        if t in want: out.append(dict(event_index=t,n=graph.n,edges=np.asarray(graph.edges,dtype=np.int64).copy()))
    if len(events) and 'edges' in arrays and 'tags' in arrays:
        native={tuple(sorted(map(int,e))):int(tag) for e,tag in zip(arrays['edges'],arrays['tags'])}
        replayed={tuple(sorted(map(int,e))):int(graph.tags[e]) for e in graph.edges}
        if native!=replayed: raise ValueError('replayed final edge/tag state differs from verified snapshot')
    if want and (not out or out[-1]['event_index']!=max(want)): raise ValueError('requested event checkpoint unavailable')
    if out: out[0]['event_parent_events']=parent_events
    else: out=[dict(event_index=len(events),n=graph.n,edges=np.asarray(graph.edges,dtype=np.int64).copy(),event_parent_events=parent_events)]
    return out


def _verified_generation_sequence(task,g,tag):
    snapshots=[]; event_indices=[]
    for generation in m.ALL_GENERATIONS:
        if generation>g: break
        try: n,edges,_=_graph(task,generation,tag)
        except (FileNotFoundError,ValueError): return None,'BLOCKED_MISSING_CONSECUTIVE_SNAPSHOT'
        meta=_snapshot_metadata(task,generation,tag,n,edges)
        if meta['status']!='VERIFIED': return None,'BLOCKED_UNVERIFIED_CONSECUTIVE_METADATA'
        snapshots.append((n,edges));event_indices.append(int(meta['metadata'].get('event_index',0)))
    if len(snapshots)<2:return None,'UNRESOLVED_NEED_CONSECUTIVE_SNAPSHOTS'
    if any(b<=a for a,b in zip(event_indices,event_indices[1:])): return None,'BLOCKED_NONINCREASING_EVENT_INDEX'
    return (snapshots,event_indices),'READY'


def _source_vectors(n, edges):
    adj=_adjacency(n,edges)
    # Rank a deterministic bounded vertex sample, never all-vertex BFS or an N×N basis.
    sample=np.unique(np.linspace(0,n-1,min(n,SOURCES),dtype=int))
    score=np.zeros(n)
    for s in sample:
        dist=_distances(adj,int(s));score += dist
    score/=len(sample)
    order=np.argsort(score,kind='stable'); k=max(1,min(len(order),n//4))
    central=int(order[0]); peripheral=int(order[-1]); uniform=int(sample[0])
    indices={'uniform':uniform,'central':central,'peripheral':peripheral}
    result={}
    for name,ix in indices.items():
        vec=np.zeros(n,dtype=float);vec[ix]=1.;result[name]=vec
    return result,score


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


def _arrival_curve(times, fields, thresholds):
    """First threshold crossing per vertex; absent crossings are right-censored."""
    t=np.asarray(times,float); a=np.asarray(fields,float)
    if a.ndim!=2 or len(t)!=len(a): raise ValueError('arrival fields must be time × vertex')
    rows=[]
    for threshold in thresholds:
        hit=np.abs(a)>=float(threshold); ever=hit.any(axis=0)
        first=np.full(a.shape[1],np.nan)
        if np.any(ever): first[ever]=t[np.argmax(hit[:,ever],axis=0)]
        vals=first[ever]
        rows.append(dict(threshold=float(threshold),detected=int(ever.sum()),censored=int((~ever).sum()),
            fraction_detected=float(ever.mean()),arrival_quantiles={str(q):float(np.quantile(vals,q)) if len(vals) else None for q in QUANTILES}))
    return rows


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
    maxiter=500
    try: vals,vecs=eigsh(L,k=2,which='SM',return_eigenvectors=True,tol=1e-6,maxiter=maxiter,ncv=min(n,max(24,2*2+8)))
    except Exception as exc:return dict(status='FAILED',error=repr(exc))
    order=np.argsort(vals);vals=vals[order];vecs=vecs[:,order];residuals=[float(np.linalg.norm(L@vecs[:,i]-vals[i]*vecs[:,i])) for i in range(len(vals))]
    gap=float(vals[1]);residual=float(residuals[1])
    if not np.isfinite(gap) or gap<=0 or residual>1e-5:
        return dict(status='UNRESOLVED',reason='spectral gap residual/positivity check failed',eigenvalues=vals.tolist(),residuals=residuals,maxiter=maxiter)
    return dict(status='COMPUTED',gap=gap,relaxation_time=1/gap,residual=residual,eigenvalues=vals.tolist(),residuals=residuals,
        maxiter=maxiter,tolerance=1e-6,operator='symmetric normalized Laplacian')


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
    words=_seed_words(task,g,tag)
    return np.random.default_rng(np.random.SeedSequence(words))


def _seed_words(task,g,tag):
    # Parameters are protocol percent units; ×100 gives integer basis points.
    return [20261222,int(task.family),int(task.history),int(task.root),int(round(100*task.q)),int(round(100*task.a)),int(round(100*task.b)),int(g),0 if tag=='base' else 1]


def _graph(task,g,tag):
    p=runner.cheap_path(task,g,tag); row=json.loads(p.read_text())
    if row.get('status')!='COMPUTED': raise ValueError(f'{tag} snapshot unavailable')
    with np.load(p.with_suffix('.npz')) as d: n=int(d['n']); edges=np.asarray(d['edges'],dtype=np.int64)
    if row['graph_sha256'] != m.mg4.run.hash_edges(edges): raise ValueError(f'{tag} graph hash mismatch')
    return n,edges,row


def _snapshot_metadata(task,g,tag,n,edges):
    """Verify A's independent v1 sidecar when present; never infer rewired tags."""
    folder=runner.task_folder(task); stem=f'g{g}-{tag}'
    meta_path=folder/f'{stem}.meta-v1.json'; data_path=folder/f'{stem}.meta-v1.npz'
    if not meta_path.exists(): return dict(status='NOT_PRESENT')
    meta=json.loads(meta_path.read_text())
    if meta.get('schema')!='mgrel05.graph-snapshot' or meta.get('schema_version')!=1:
        raise ValueError('unsupported graph metadata schema')
    if meta.get('task_id')!=task.key or int(meta.get('generation',-1))!=int(g): raise ValueError('metadata task/generation mismatch')
    if meta.get('graph_sha256')!=m.mg4.run.hash_edges(edges): raise ValueError('metadata/native graph hash mismatch')
    if int(meta.get('n',-1))!=n or int(meta.get('M',-1))!=len(edges): raise ValueError('metadata size mismatch')
    if meta.get('metadata_status')!='COMPLETE':
        return dict(status=meta.get('metadata_status','BLOCKED'),reason='no verified tag/ancestry transfer for perturbed snapshot',metadata=meta)
    if not data_path.exists(): raise ValueError('complete metadata sidecar lacks NPZ payload')
    if meta.get('metadata_payload_sha256')!=m.mg4.run.hash_file(data_path): raise ValueError('metadata payload hash mismatch')
    with np.load(data_path) as data:
        arrays={key:np.asarray(data[key]) for key in data.files}
    for key,value in arrays.items():
        if meta.get(f'{key}_sha256')!=runner.array_hash(value): raise ValueError(f'metadata {key} hash mismatch')
    if not np.array_equal(arrays.get('edges'),edges): raise ValueError('metadata edge ordering differs from native graph')
    if arrays.get('tags',np.empty(0)).shape!=(len(edges),): raise ValueError('edge tag alignment mismatch')
    return dict(status='VERIFIED',metadata=meta,arrays=arrays)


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
    n,edges,source=_graph(task,g,tag); meta=_snapshot_metadata(task,g,tag,n,edges); adj=_adjacency(n,edges)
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
        exponent=float(fit['exponent'])
        if factor!=0 and exponent<=0:return dict(fit=fit,estimate=None,status='NOT_IDENTIFIABLE',reason='nonpositive slope cannot define a positive transport dimension')
        val=factor/exponent if factor!=0 else exponent
        return dict(fit=fit,estimate=float(val),status='NOT_IDENTIFIABLE')
    dh=dict(fit=volfit,estimate=volfit.get('exponent'),status='NOT_IDENTIFIABLE' if volfit.get('exponent') is not None else volfit['status'])
    ds=dimension(0,retfit)
    if ds['estimate'] is not None: ds['estimate']=-2*retfit['exponent']
    dw=dimension(2,msdfit)
    # E6 partitions are reported separately from the legacy geometry fits.
    mm=_maximal_matching_map(n,edges)
    has_birth=meta['status']=='VERIFIED' and 'vertex_birth' in meta['arrays']
    an=np.unique(meta['arrays']['vertex_birth'],return_inverse=True)[1] if has_birth else _ancestral_gadget_map(n,edges)
    mmn,mme=_contract(n,edges,mm); ann,ane=_contract(n,edges,an)
    extended=propagation(n,edges)
    prop_summary={}
    degrees=np.asarray([len(x) for x in adj],float);sqrt_degree=np.sqrt(degrees)
    for cls,pr in extended.items():
        h=[]; source_vertex=int(np.argmax(pr['source'])); heat_fields=[]
        for t,x in zip((.25,.5,1.,2.),pr['heat']):
            h.append(dict(time=t,ordinary_sum=float(x.sum()),degree_weighted_mass=float(sqrt_degree@x),radius=_radius_summary(adj,source_vertex,x),l2=float(np.linalg.norm(x))))
            heat_fields.append(x)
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
                                 field_l2=float(np.linalg.norm(x)),velocity_l2=float(np.linalg.norm(v)),_field=np.asarray(x)))
            w.append(dict(kappa=kappa,dt=dt,rows=rows))
        wave_err=[]
        for kappa in KAPPAS:
            coarse=next(z for z in w if z['kappa']==kappa and z['dt']==DT_STEPS[0])['rows']
            fine=next(z for z in w if z['kappa']==kappa and z['dt']==DT_STEPS[1])['rows']
            for a,b in zip(coarse,fine):
                wave_err.append(dict(kappa=kappa,time=a['time'],dt_coarse=DT_STEPS[0],dt_fine=DT_STEPS[1],relative_l2_difference=float(np.linalg.norm(a['_field']-b['_field'])/max(np.linalg.norm(b['_field']),1e-14))))
            for row in coarse+fine: row.pop('_field',None)
        prop_summary[cls]=dict(source_vertex=source_vertex,source_weight=1.0,heat=h,
            heat_arrival=_arrival_curve((.25,.5,1.,2.),heat_fields,THRESHOLDS),wave=w,dt_halving=wave_err,
            source_rank_mean_distance=float(np.mean(pr['rank'])))
    generation_sequence,sequence_status=_verified_generation_sequence(task,g,tag)
    growing=(growing_generation_probe(generation_sequence[0],event_indices=generation_sequence[1])
             if sequence_status=='READY' else dict(status=sequence_status,reason='requires consecutive verified generation snapshots'))
    record=dict(status='COMPUTED',task=task.as_dict(),generation=g,tag=tag,source_graph_sha256=source['graph_sha256'],snapshot_sha256=m.mg4.run.hash_file(runner.cheap_path(task,g,tag).with_suffix('.npz')),
      operator='simple undirected unweighted graph; discrete-time degree-normalized random walk P(u,v)=1/deg(u); source-uniform, no dense matrix',normalization='return fraction over source×walks; source-uniform graph-distance squared displacement',
      n=n,m=int(len(edges)),sources=int(len(sources)),source_rule='all vertices when N<=32; otherwise 32 uniform vertices from task/g/tag keyed SeedSequence',seed_words=_seed_words(task,g,tag),
      radii=RADII.tolist(),ball_volume=volumes.tolist(),times=TIMES.tolist(),return_probability=ret.tolist(),return_mc_se=ret_se.tolist(),msd_graph_distance=msd_values.tolist(),msd_mc_se=msd_se.tolist(),sampled_effective_diameter_q90=distance_scale,
      metadata_status=meta['status'],ancestry=(_ancestry_summary(n,edges,meta['arrays'],task=task) if meta['status']=='VERIFIED' and 'event_parent_edges' in meta['arrays'] else dict(status='BLOCKED',reason='verified stable event endpoint metadata unavailable')),
      stationary_weighted=dict(source_measure='degree/sum(degree)',source_sample=stationary_sources.tolist(),return_probability=stationary_ret.tolist(),return_mc_se=stationary_ret_se.tolist(),msd_graph_distance=stationary_msd.tolist(),msd_mc_se=stationary_msd_se.tolist()),fits=dict(dH=dh,ds=ds,dw=dw),errors=dict(return_walks=WALKS,source_sample=int(len(sources)),bfs_cutoff=int(TIMES[-1])),
      coarse_graining=dict(maximal_matching=dict(rule='lexicographic greedy maximal matching; collapse matched pairs; simple quotient',vertices=mmn,edges=int(len(mme)),mapping=mm.tolist()),ancestral_birth_gadget=dict(rule='exact recorded vertex_birth event IDs' if has_birth else 'vertex ID block proxy; metadata unavailable',vertices=ann,edges=int(len(ane)),mapping=an.tolist(),status='VERIFIED_BIRTH_GROUPING' if has_birth else 'PROXY_NOT_ANCESTRAL')),
      E6=dict(tag_correlation_length=(_tag_geometry_correlation(n,edges,meta['arrays']['tags'],seed=int(task.history)+int(g)) if meta['status']=='VERIFIED' else dict(status='BLOCKED',reason='verified edge-level tags unavailable',metadata_status=meta['status'])),transport_crossover=_transport_change(TIMES,ret),relaxation=_relaxation(n,edges),
        coarse_graining=dict(maximal_matching=dict(vertices=mmn,edges=int(len(mme))),ancestral_birth_gadget=dict(vertices=ann,edges=int(len(ane)),status='VERIFIED_BIRTH_GROUPING' if has_birth else 'PROXY_NOT_ANCESTRAL'))),
      propagation=dict(operator='symmetric normalized L=I-D^-1/2 A D^-1/2; no dense graph operator',time_basis='probe time; distinct from growth generation and integrator dt',kappa=list(KAPPAS),dt=list(DT_STEPS),thresholds=list(THRESHOLDS),mass_quantiles=list(QUANTILES),sources=prop_summary,checks='degree-weighted heat mass; wave quadratic energy residual and dt-halving field difference recorded'),
      growing_dynamics=growing,event_level_dynamics=dict(status='BLOCKED_COST_NOT_RELEASED',reason='event-level solver applies sparse operator evolution after every growth event; only synthetic short reference is supported',
        planned_cost=dict(events=int(meta.get('metadata',{}).get('event_index',0)),graph_rebuilds_per_event=1,sparse_wave_steps_per_event=int(round(1/DT_STEPS[-1]))),
        transfer_contract=_growing_transfer_contract(meta.get('metadata',{})) if meta.get('metadata') else None),
      checks=dict(edge_count=int(len(edges)),all_degrees_positive=True,connected=True),elapsed_seconds=time.monotonic()-start,
      software_sha256={p.name:hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in (Path(__file__),Path(runner.__file__),Path(m.__file__))})
    _atomic(path,record);return dict(status='COMPUTED',result=str(path),fits=record['fits'],seconds=record['elapsed_seconds'])
