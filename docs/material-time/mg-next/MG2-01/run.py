"""MG2-01, frozen perturbation and graph diagnostics."""
import argparse
import hashlib
import json
import resource
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import diags, eye
from scipy.sparse.csgraph import shortest_path, connected_components
from scipy.sparse.linalg import eigsh, splu, LinearOperator, spsolve

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
import grammar_spectral as gs
from grammar_transport import adjacency
from relational_growth_grammar import GADGETS, step, sync

resource.setrlimit(resource.RLIMIT_AS, (3 * 2**30, 3 * 2**30))


def rng(model, replicate, stream):
    return np.random.default_rng(np.random.SeedSequence([20261220, 1, model, replicate, stream]))


def canonical(a, b):
    return min(a, b), max(a, b)


class Perturbation:
    def __init__(self, edges, n, generator):
        self.edges = [canonical(*e) for e in edges]
        self.original = set(self.edges)
        self.index = {e: i for i, e in enumerate(self.edges)}
        self.neighbors = [set() for _ in range(n)]
        for a, b in self.edges:
            self.neighbors[a].add(b)
            self.neighbors[b].add(a)
        self.degrees = [len(v) for v in self.neighbors]
        self.generator = generator
        self.changed = 0

    def replace(self, old, new):
        index = self.index.pop(old)
        self.index[new] = index
        self.edges[index] = new
        a, b = old
        self.neighbors[a].remove(b)
        self.neighbors[b].remove(a)
        a, b = new
        self.neighbors[a].add(b)
        self.neighbors[b].add(a)
        self.changed += int(old in self.original) - int(new in self.original)

    def advance(self, fraction):
        accepted = attempts = 0
        m = len(self.edges)
        while self.changed / m < fraction and attempts < 20 * m:
            attempts += 1
            b, c = self.edges[int(self.generator.integers(m))]
            if self.generator.integers(2):
                b, c = c, b
            left = sorted(self.neighbors[b] - {c})
            right = sorted(self.neighbors[c] - {b})
            if not left or not right:
                continue
            a = left[int(self.generator.integers(len(left)))]
            d = right[int(self.generator.integers(len(right)))]
            if a == d or c in self.neighbors[a] or d in self.neighbors[b]:
                continue
            self.replace(canonical(a, b), canonical(a, c))
            self.replace(canonical(c, d), canonical(b, d))
            accepted += 1
        assert [len(v) for v in self.neighbors] == self.degrees
        assert self.changed == len(self.original - set(self.edges))
        assert len(set(self.edges)) == m
        return dict(target=fraction, achieved=self.changed / m, changed=self.changed,
                    attempts=attempts, accepted=accepted, rejected=attempts-accepted,
                    reached=self.changed / m >= fraction)


def random_graph(degree, generator):
    stubs = np.repeat(np.arange(len(degree)), degree.astype(int))
    reasons = dict(loop=0, duplicate=0, disconnected=0)
    for trial in range(1, 257):
        edges = [canonical(*e) for e in generator.permutation(stubs).reshape(-1, 2)]
        if any(a == b for a, b in edges):
            reasons['loop'] += 1
            continue
        if len(set(edges)) < len(edges):
            reasons['duplicate'] += 1
            continue
        try:
            adjacency(edges, len(degree))
        except AssertionError:
            reasons['disconnected'] += 1
            continue
        return edges, dict(trials=trial, rejected=reasons)
    return None, dict(status='BLOCKED', trials=256, rejected=reasons)


def bridges(A, degree):
    n = len(degree)
    disc = np.full(n, -1, dtype=int)
    low = np.zeros(n, dtype=int)
    parent = np.full(n, -1, dtype=int)
    volume = degree.copy()
    size = np.ones(n, dtype=int)
    start_order = [0]
    disc[0] = 0
    stack = [(0, A.indptr[0])]
    cuts = []
    while stack:
        v, pos = stack[-1]
        if pos < A.indptr[v+1]:
            w = A.indices[pos]
            stack[-1] = v, pos+1
            if w == parent[v]:
                continue
            if disc[w] == -1:
                parent[w] = v
                disc[w] = low[w] = len(start_order)
                start_order.append(w)
                stack.append((w, A.indptr[w]))
            else:
                low[v] = min(low[v], disc[w])
        else:
            stack.pop()
            p = parent[v]
            if p >= 0:
                if low[v] > disc[p]:
                    cuts.append((disc[v], size[v], volume[v]))
                low[p] = min(low[p], low[v])
                size[p] += size[v]
                volume[p] += volume[v]
    masks = {}
    for radius in (16, 64):
        diff = np.zeros(n+1, dtype=int)
        for start, count, _ in cuts:
            if count <= n-count and count <= radius:
                diff[start] += 1
                diff[start+count] -= 1
            elif n-count <= radius:
                diff[0] += 1
                diff[start] -= 1
                diff[start+count] += 1
                diff[n] -= 1
        mask = np.empty(n, dtype=bool)
        mask[start_order] = np.cumsum(diff[:-1]) > 0
        masks[radius] = mask
    counts = [min(count, n-count) for _, count, _ in cuts]
    unique, freq = np.unique(counts, return_counts=True)
    total = degree.sum()
    return dict(count=len(cuts), smaller_side_histogram=dict(zip(unique.tolist(), freq.tolist())),
                conductances=[float(1/min(v,total-v)) for _, _, v in cuts],
                F16=float(masks[16].mean()), F64=float(masks[64].mean())), masks


def contiguous_fit(radii, values, n, volume):
    valid = np.flatnonzero((volume >= 8) & (volume <= n/10) & np.isfinite(values) & (values > 0))
    if not valid.size:
        return None
    ids = max(np.split(valid, np.where(np.diff(valid) != 1)[0]+1), key=len)
    if len(ids) < 4:
        return None
    coef, cov = np.polyfit(np.log(radii[ids]), np.log(values[ids]), 1, cov=True)
    return dict(exponent=float(coef[0]), se=float(np.sqrt(cov[0,0])), radii=radii[ids].tolist())


def distance_and_diffusion(A, degree, model, rep, generation):
    n = len(degree)
    sources = rng(model, rep, 100+generation).choice(n, 32, replace=False)
    distances = shortest_path(A, directed=False, unweighted=True, indices=sources)
    radii = 2 ** np.arange(0, int(np.ceil(np.log2(distances.max())))+1)
    volumes = np.array([(distances <= radius).sum(axis=1) for radius in radii]).T
    volume = np.median(volumes, axis=0)
    mean = distances.sum(axis=1)/(n-1)
    lap = (diags(degree)-A).tocsr()
    exit_times = np.full(volumes.shape, np.nan)
    residual = 0.
    # Fit scope is the same independently chosen volume window.
    for j in np.flatnonzero((volume >= 8) & (volume <= n/10)):
        radius = radii[j]
        for i, source in enumerate(sources):
            ball = np.flatnonzero(distances[i] <= radius)
            if ball.size == n:
                continue
            matrix = lap[ball][:, ball]
            T = spsolve(matrix, degree[ball])
            residual = max(residual, float(np.max(abs(matrix @ T-degree[ball]))))
            exit_times[i,j] = T[np.searchsorted(ball,source)]
    valid = np.isfinite(exit_times).any(axis=0)
    median_exit = np.full(len(radii), np.nan)
    median_exit[valid] = np.nanmedian(exit_times[:,valid], axis=0)
    return dict(sources=sources.tolist(), mean_distance=float(mean.mean()),
                source_se=float(mean.std(ddof=1)/np.sqrt(32)), radii=radii.tolist(),
                volumes=volumes.tolist(), dh=contiguous_fit(radii, volume,n,volume),
                exit_times=[[float(x) if np.isfinite(x) else None for x in row] for row in exit_times],
                dw=contiguous_fit(radii, median_exit,n,volume), max_exit_residual=residual)


def projectors(L, A, degree, masks, model, rep, generation):
    n = len(degree)
    shift = -1e-8
    try:
        if n <= 1038:
            exact, _ = np.linalg.eigh(L.toarray())
        else:
            exact = None
        if n>1038 and model in (3,4):
            options = dict(which='SA', maxiter=1000)
            solver_name = 'unshifted Lanczos'
        else:
            lu = splu((L-shift*eye(n)).tocsc())
            inverse = LinearOperator(L.shape, matvec=lu.solve, dtype=float)
            options = dict(sigma=shift, which='LM', OPinv=inverse)
            solver_name = 'shift-invert Lanczos'
        starts = []
        bases = []
        for j in range(2):
            vals, V = eigsh(L, k=40, ncv=100, **options,
                            tol=1e-10, v0=rng(model,rep,300+2*generation+j).normal(size=n))
            perm = np.argsort(vals)
            vals, V = vals[perm], V[:,perm]
            residual = np.linalg.norm(L @ V - V*vals, axis=0)
            starts.append(dict(eigenvalues=vals.tolist(), residuals=residual.tolist()))
            bases.append((vals,V,residual))
        result = dict(starts=starts, solver=solver_name)
        for k in (8,16):
            ranks = []
            projections = []
            for vals,V,residual in bases:
                tol = max(1e-12, 1e-5*vals[k],10*residual.max())
                rank = int(np.searchsorted(vals,vals[k]+tol,side='right')-1)
                ranks.append(rank)
                if rank >= len(vals)-1 or residual.max()>1e-8:
                    break
                if exact is not None and np.searchsorted(exact,exact[k]+tol,side='right')-1 != rank:
                    break
                projections.append(V[:,1:rank+1])
            if len(projections)!=2 or ranks[0]!=ranks[1]:
                result[str(k)] = dict(status='UNVERIFIED', ranks=ranks)
                continue
            overlap = np.linalg.norm(projections[0].T@projections[1],'fro')**2/ranks[0]
            if overlap < 1-1e-5:
                result[str(k)] = dict(status='UNVERIFIED', ranks=ranks, overlap=float(overlap))
                continue
            diagonal = (projections[0]**2).sum(axis=1)
            result[str(k)] = dict(status='COMPUTED', rank=ranks[0], overlap=float(overlap),
                                  PR=float(ranks[0]**2/(n*np.dot(diagonal,diagonal))),
                                  trap_share={str(r):float(diagonal[mask].sum()/ranks[0]) for r,mask in masks.items()})
        order = np.argsort(bases[0][1][:,1]/np.sqrt(degree))
        position=np.empty(n,dtype=int)
        position[order]=np.arange(n)
        sweep=np.zeros(n+1)
        u,v=A.nonzero()
        for a,b in zip(u[u<v],v[u<v]):
            start,end=sorted((position[a],position[b]))
            sweep[start+1]+=1
            sweep[end+1]-=1
        volumes=np.cumsum(degree[order])[:-1]
        result['spectral_sweep_conductance']=float(np.min(np.cumsum(sweep)[1:n]/np.minimum(volumes,degree.sum()-volumes)))
        return result
    except (RuntimeError, ValueError, MemoryError) as error:
        return dict(status='UNVERIFIED', reason=str(error))


def spectrum(L, degree, model, rep, generation):
    n=len(degree)
    if n<=1038:
        return dict(method='exact', **gs.exact_reference(L,n))
    zero=np.sqrt(degree/degree.sum())
    zgen=rng(model,rep,200+generation)
    probes=[2*zgen.integers(0,2,size=n,dtype=np.int8).astype(float)-1 for _ in range(32)]
    stages=[]
    for orders in [(256,512),(512,1024)]:
        gs.ORDERS=orders
        pairs=[gs.quadrature(L,zero,z,n)[0] for z in probes]
        # probe, order, P/K, time
        array=np.asarray(pairs)
        low=gs.estimate(array[:,0,0],array[:,0,1])
        high=gs.estimate(array[:,1,0],array[:,1,1])
        first=gs.estimate(array[:16,1,0],array[:16,1,1])
        second=gs.estimate(array[16:,1,0],array[16:,1,1])
        nominal,robust,nested,split=gs.masks(high,n,low,first,second)
        stages.append(dict(orders=orders,lower=low,higher=high,first=first,second=second,
                           nominal=nominal,robust=robust,nested=nested,split=split,
                           plateau=gs.plateau(robust&nested&split,high['ds'])))
        if not np.any(robust & split & ~nested):
            break
    return dict(method='SLQ',stages=stages,plateau=stages[-1]['plateau'])


def measure(edges,n,model,rep,generation):
    A,degree=adjacency(edges,n)
    inv=diags(1/np.sqrt(degree))
    L=(eye(n)-inv@A@inv).tocsr()
    bridge,masks=bridges(A,degree)
    return dict(n=n,edge_count=len(edges),degree_histogram=np.bincount(degree.astype(int)).tolist(),
                graph_sha256=hashlib.sha256(np.asarray(sorted(canonical(*e) for e in edges),dtype='<i8').tobytes()).hexdigest(),
                geometry=distance_and_diffusion(A,degree,model,rep,generation), bridges=bridge,
                modes=projectors(L,A,degree,masks,model,rep,generation),
                spectrum=spectrum(L,degree,model,rep,generation))


def reproduce():
    reference=json.loads((HERE.parent.parent/'grammar-spectral-results.json').read_text())
    rows=[]
    for model,name in ((1,'D'),(2,'T')):
        edges=[(0,1)];n=2
        old=np.random.default_rng(np.random.SeedSequence([20261219,model,12]))
        while len(edges)<6**4:
            n=step(edges,n,GADGETS[name][0],old)
        A,d=adjacency(edges,n)
        inv=diags(1/np.sqrt(d))
        result=gs.exact_reference(eye(n)-inv@A@inv,n)
        ref=next(r['exact'] for r in reference['rows'] if r['model']==name and r['replicate']==12 and r['generation']==4)
        error={k:float(np.max(abs(np.asarray(ref[k])-result[k]))) for k in ('P','ds','slope')}
        rows.append(dict(model=name,replicate=12,generation=4,error=error,plateau=result['plateau'],
                         archived_plateau=ref['plateau'],passed=max(error.values())<1e-10))
    return rows


def run(budget):
    start=time.monotonic()
    path=HERE/'results.json'
    result=json.loads(path.read_text()) if path.exists() else dict(
        model_id='MG2-GEOM-PERTURB',parent='MG06 grammar D/T',seed_namespace=[20261220,1],
        assumptions='dimensionless, simple connected degree-preserving local switches; reference spectral grid',
        parameters=dict(generations=[3,4,5,6],histories=list(range(31,37)),thresholds=[0,.02,.1,.25],
                        spectral_probes=32,orders=[256,512,1024]),times=gs.T.tolist(),
        controls=reproduce(),rows=[],status='OPEN')
    completed={tuple(r['key']) for r in result['rows']}
    result.setdefault('execution_sessions', []).append(dict(previous_cells=len(completed), prior_code_sha256=result.get('hashes',{}).get('run.py'), budget_seconds=budget, priority='G1 prerequisite cells first at generation 6'))
    def save():
        result['elapsed_this_session_seconds']=time.monotonic()-start
        result['hashes']={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('PROTOCOL.md','run.py')}
        result['command']='OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --budget '+str(budget)
        result['expected_cells']=4*(2*6*4+2*4+2*6+1)
        result['completed_cells']=len(result['rows'])
        temp=path.with_suffix('.tmp')
        temp.write_text(json.dumps(gs.serial(result),allow_nan=False))
        temp.replace(path)
    save()
    # Deterministic reconstruction of every nested growth and perturbation trajectory.
    growth={}
    for model,name in ((1,'D'),(2,'T')):
        for rep in [0,*range(31,37)]:
            growth[model,rep]=[[(0,1)],2,rng(model,rep,0)]
    for generation, phase in [(3,'all'),(4,'all'),(5,'all'),(6,'priority'),(6,'random'),(6,'remaining')]:
        for (model,rep),state in growth.items():
            name='D' if model==1 else 'T'
            edges,n,generator=state
            while len(edges)<6**generation:
                if rep==0:
                    edges,n=sync(edges,n,GADGETS[name][0])
                else:
                    n=step(edges,n,GADGETS[name][0],generator)
            state[:2]=edges,n
            perturb=Perturbation(edges,n,rng(model,rep,10+generation))
            for fraction in (0,.02,.1,.25):
                key=[name,'sync' if rep==0 else 'async',rep,generation,fraction]
                info=perturb.advance(fraction)
                priority = bool(rep and (fraction == 0 or (model == 1 and fraction == .1)))
                if phase == 'random' or (phase == 'priority' and not priority):
                    continue
                if tuple(key) in completed or any(r['key']==key for r in result['rows']):
                    continue
                if time.monotonic()-start>=budget:
                    result['stopped_before']=key
                    save()
                    return
                row=dict(key=key,perturbation=info)
                if info['reached']:
                    row.update(measure(perturb.edges,n,model,rep,generation))
                else:
                    row['status']='BLOCKED'
                result['rows'].append(row)
                save()
                print(key,flush=True)
            if rep:
                key=[name,'random',rep,generation,0]
                if phase != 'priority' and tuple(key) not in completed and not any(r['key']==key for r in result['rows']):
                    if time.monotonic()-start>=budget:
                        result['stopped_before']=key
                        save()
                        return
                    _,degree=adjacency(edges,n)
                    control,info=random_graph(degree,rng(model,rep,400+generation))
                    row=dict(key=key,random_control=info)
                    if control is not None:
                        row.update(measure(control,n,model+2,rep,generation))
                    else:
                        row['status']='BLOCKED'
                    result['rows'].append(row)
                    save()
        n=2+4*(6**generation-1)//5
        key=['P','path',0,generation,0]
        if phase not in ('priority','random') and tuple(key) not in completed and not any(r['key']==key for r in result['rows']):
            row=dict(key=key,**measure([(i,i+1) for i in range(n-1)],n,5,0,generation))
            result['rows'].append(row)
            save()
    result['status']='COMPUTED'
    save()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=float,default=1200)
    run(parser.parse_args().budget)
