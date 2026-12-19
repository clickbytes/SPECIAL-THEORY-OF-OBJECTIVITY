"""Finite cubic graph stationary distribution under a bounded local path drive."""
import argparse
from collections import Counter, deque
from functools import lru_cache
import json
import math
from pathlib import Path
import sys
import time

import numpy as np
from scipy.linalg import solve
from scipy.special import logsumexp

from coherent_selection import graph_info, graph_orbits, neighbors, relabel_graph
from coherent_size import canonicalize, CATALOGUE
from relational_exact import metrics


B_VALUES = (0, .25, 1, 4)
GAMMAS = (0, -1, 1)
NORMALIZATION = 150


def switched(graph, path):
    a, b, c, d = path
    changed = list(graph)
    for i, j in ((a, b), (c, d), (a, c), (b, d)):
        changed[i] ^= 1 << j
        changed[j] ^= 1 << i
    return tuple(changed)


def support(graph, path):
    mask = 0
    for v in path:
        mask |= (1 << v) | graph[v]
    return mask


def cycles(graph, mask):
    vertices = list(neighbors(mask))
    triangles_times_three = 0
    squares_times_two = 0
    for i, a in enumerate(vertices):
        for b in vertices[i+1:]:
            c = (graph[a] & graph[b] & mask).bit_count()
            if graph[a] & (1 << b):
                triangles_times_three += c
            squares_times_two += c * (c-1) // 2
    assert triangles_times_three % 3 == 0 and squares_times_two % 2 == 0
    return triangles_times_three // 3, squares_times_two // 2


def graph_channels(graph):
    hits = Counter()
    for b, mask in enumerate(graph):
        for c in neighbors(mask):
            for a in neighbors(graph[b] & ~(1 << c)):
                for d in neighbors(graph[c] & ~(1 << b)):
                    if a == d or graph[a] & (1 << c) or graph[b] & (1 << d):
                        continue
                    path = (a,b,c,d)
                    reverse = (a,c,b,d)
                    changed = switched(graph, path)
                    assert switched(changed, reverse) == graph
                    assert not changed[a] & (1 << b) and not changed[c] & (1 << d)
                    mask0, mask1 = support(graph,path), support(changed,reverse)
                    assert mask0 == mask1 and mask0.bit_count() <= 10
                    t0,c0 = cycles(graph, mask0)
                    t1,c1 = cycles(changed, mask1)
                    numerator = t0*c1 - t1*c0
                    assert abs(numerator) <= NORMALIZATION
                    hits[changed,numerator] += 1
    assert all(w % 2 == 0 for w in hits.values())
    return hits


def exact_decomposition(graph, cap):
    """Maximize retained edges among connected component partitions (cap vertices)."""
    n = len(graph)
    subsets = [[] for _ in range(n)]
    for mask in range(1,1<<n):
        if mask.bit_count() > cap:
            continue
        root = mask & -mask
        seen = root
        while True:
            next_seen = seen
            for v in neighbors(seen):
                next_seen |= graph[v] & mask
            if next_seen == seen:
                break
            seen = next_seen
        if seen != mask:
            continue
        internal = sum((graph[v] & mask).bit_count() for v in neighbors(mask)) // 2
        subsets[root.bit_length()-1].append((mask,internal))
    @lru_cache(None)
    def best(mask):
        if not mask:
            return 0
        root = (mask & -mask).bit_length()-1
        return max(internal+best(mask^part) for part,internal in subsets[root] if part & mask == part)
    return (3*n//2-best((1<<n)-1))/n


def build_catalogue(graphs, mult, deadline, relabel_check=True):
    n = len(graphs[0]); index = {g:i for i,g in enumerate(graphs)}
    all_channels = []
    info = []
    for i,g in enumerate(graphs):
        if time.monotonic() > deadline:
            raise TimeoutError(f'n={n} after {i}/{len(graphs)} class channels')
        orig = graph_channels(g)
        grouped = Counter()
        for (h,d),count in orig.items():
            canon,_ = canonicalize(h)
            grouped[index[canon],d] += count
        if relabel_check:
            perm = [(n-1-i+3)%n for i in range(n)]
            inverse = [perm.index(i) for i in range(n)]
            re = graph_channels(relabel_graph(g,perm))
            unmapped = Counter({(relabel_graph(h,inverse),d):count for (h,d),count in re.items()})
            assert orig == unmapped
        all_channels.append(grouped)
        item = graph_info(g,int(mult[i]))
        assert 2*item['move_degree'] == sum(orig.values())
        item['cut_fractions'] = {str(cap):exact_decomposition(g,cap) for cap in (2,4)}
        info.append(item)
    for i, row in enumerate(all_channels):
        for (j,d), count in row.items():
            assert all_channels[j][i,-d] > 0
            assert mult[i]*count == mult[j]*all_channels[j][i,-d]
    return all_channels, info


def rate_terms(channels, F, b, gamma):
    n=len(F); Q=np.zeros((n,n)); directed={}
    for i,row in enumerate(channels):
        for (j,d),count in row.items():
            rate = count*.5*np.exp(min(0.,b*(F[j]-F[i])) + gamma*d/NORMALIZATION)
            assert rate > 0 and np.isfinite(rate)
            directed[i,j,d]=rate
            if i!=j:
                Q[i,j]+=rate
    Q-=np.diag(Q.sum(axis=1))
    assert np.max(abs(Q.sum(axis=1))) <= 1e-10
    return Q,directed


def stationary(Q,pi):
    # Scale the stationary equation by the exact reversible reference pi.
    # This avoids absolute errors along extremely small stationary components.
    M=Q.T * (pi[None,:]/pi[:,None])
    ref=int(np.argmax(pi))
    M[ref,:]=0
    M[ref,ref]=1.
    rhs=np.zeros(len(pi)); rhs[ref]=1.
    f=solve(M,rhs)
    assert np.min(f)>0 and np.all(np.isfinite(f))
    p=pi*f; p/=p.sum()
    assert abs(p.sum()-1)<=1e-10
    res=float(np.max(abs(p@Q)))
    assert res<=1e-9
    # Relative to stationary traffic: additional diagnostic, not a gate retuned to result.
    rel=float(np.max(abs(p@Q)/np.maximum(p*(-np.diag(Q)),1e-300)))
    return p,res,rel


def affinity_witness(directed,n):
    adjacency=[[] for _ in range(n)]
    for (i,j,d),r in sorted(directed.items()):
        a=float(np.log(r/directed[j,i,-d]))
        adjacency[i].append((j,d,a))
    potentials={0:0.}; parent={}; todo=deque([0]); max_cycle=None
    while todo:
        i=todo.popleft()
        for j,d,a in adjacency[i]:
            if j not in potentials:
                potentials[j]=potentials[i]+a
                parent[j]=(i,d)
                todo.append(j)
            else:
                value=potentials[i]+a-potentials[j]
                if max_cycle is None or abs(value)>abs(max_cycle['affinity']):
                    def tree_path(x):
                        path=[]
                        while x in parent:
                            prev,tag=parent[x];path.append([prev,x,tag]);x=prev
                        return path[::-1]
                    max_cycle=dict(affinity=float(value),tree_to_source=tree_path(i),
                                   edge=[i,j,d],tree_to_target=tree_path(j))
    assert len(potentials)==n
    return max_cycle


def currents(p,Q,directed):
    elem=0.; maximum=0.
    for (i,j,d),r in directed.items():
        x,y=p[i]*r,p[j]*directed[j,i,-d]
        l=np.log(x)-np.log(y)
        elem+=.5*(x-y)*l
        maximum=max(maximum,abs(x-y))
    coarse=0.; class_current=0.
    for i,j in zip(*np.where(Q>0)):
        x,y=p[i]*Q[i,j],p[j]*Q[j,i]
        coarse+=.5*(x-y)*(np.log(x)-np.log(y))
        class_current=max(class_current,abs(x-y))
    assert coarse <= elem+1e-9 and elem>=-1e-12 and coarse>=-1e-12
    return dict(elementary_EPR=float(elem),coarse_EPR=float(coarse),
                max_grouped_channel_current=float(maximum),max_class_current=float(class_current))


def analyze(channels,info,b,gamma,multiplicity):
    F=np.array([g['F'] for g in info]); pi=np.exp(np.log(multiplicity)+b*F-logsumexp(np.log(multiplicity)+b*F))
    Q,directed=rate_terms(channels,F,b,gamma)
    p,res,rel=stationary(Q,pi)
    ct=currents(p,Q,directed)
    witness=affinity_witness(directed,len(p))
    coarse_witness=affinity_witness({(int(i),int(j),0):Q[i,j] for i,j in zip(*np.where(Q>0))},len(p))
    if gamma==0:
        assert np.max(abs(p-pi))<=1e-9
        assert ct['elementary_EPR']<=1e-9 and ct['coarse_EPR']<=1e-9
    tv=float(abs(p-pi).sum()/2)
    row=dict(b=b,gamma=gamma,stationarity=res,relative_stationarity=rel,
             graph_probability=p.tolist(),TV_classical=tv,geometry_distribution_signal=tv>1e-3,
             nonreversible_signal=ct['elementary_EPR']>1e-10 or abs(witness['affinity'])>1e-10,
             cycle_witness=witness,coarse_cycle_witness=coarse_witness,**ct)
    for key in ('distance','diameter','conductance','F'):
        row['mean_'+key]=float(p@np.array([g[key] for g in info]))
    row['mean_cut_fractions']={str(cap):float(p@np.array([g['cut_fractions'][str(cap)] for g in info])) for cap in (2,4)}
    return row


def full_n6_check(deadline):
    data=graph_orbits(6)
    graphs=sorted(data[2]); index={g:i for i,g in enumerate(graphs)}
    canon=sorted({canonicalize(g)[0] for g in graphs}); ids=np.array([canon.index(canonicalize(g)[0]) for g in graphs])
    mult=np.bincount(ids)
    grouped,info=build_catalogue(canon,mult,deadline)
    full=[]
    for g in graphs:
        full.append(Counter({(index[h],d):count for (h,d),count in graph_channels(g).items()}))
    F=np.array([metrics(g,3)[0]/3 for g in graphs])
    results=[]
    for b in B_VALUES:
        for gamma in GAMMAS:
            pi=np.exp(b*F-logsumexp(b*F)); Q,directed=rate_terms(full,F,b,gamma)
            # Independently solve the full labelled master equation directly.
            M=Q.T.copy();M[-1,:]=1.;rhs=np.zeros(len(F));rhs[-1]=1.
            p=solve(M,rhs)
            assert min(p)>0 and max(abs(p@Q))<=1e-9
            co=analyze(grouped,info,b,gamma,mult)
            error=float(max(abs(np.bincount(ids,weights=p)-co['graph_probability'])))
            epr_error=abs(currents(p,Q,directed)['elementary_EPR']-co['elementary_EPR'])
            assert error<=1e-9 and epr_error<=1e-9
            results.append(dict(b=b,gamma=gamma,probability_error=error,elementary_EPR_error=epr_error,
                                full_labelled_cycle_witness=affinity_witness(directed,len(p)),
                                elementary_EPR=currents(p,Q,directed)['elementary_EPR']))
    return results


def run(budget):
    deadline=time.monotonic()+budget;base=json.loads(Path(__file__).with_name('coherent-size-results.json').read_text())
    full=full_n6_check(deadline);rows=[];stopped=None
    for data in base['rows']:
        n=data['n'];start=time.monotonic()
        try:
            canonicalize.cache_clear()
            graphs=[tuple(g['graph']) for g in data['graph_classes']]
            mult=[g['labeled_count'] for g in data['graph_classes']]
            assert len(graphs)==CATALOGUE[n]
            for g,count in zip(graphs,mult):
                key,auto=canonicalize(g)
                assert key==g and math.factorial(n)//auto==count
            channels,info=build_catalogue(graphs,mult,deadline)
            records=[]
            for b in B_VALUES:
                for gamma in GAMMAS:
                    if time.monotonic()>deadline:
                        raise TimeoutError(f'n={n} stationary rows {len(records)}')
                    records.append(analyze(channels,info,b,gamma,mult))
            row=dict(n=n,basis_states=sum(mult),quotient_states=len(graphs),graph_classes=info,
                     max_drive_numerator=max(abs(d) for row0 in channels for j,d in row0),records=records)
            rows.append(row)
            print(f'n={n} classes={len(graphs)} seconds={time.monotonic()-start:.3f}',file=sys.stderr,flush=True)
        except TimeoutError as e:
            stopped=str(e);break
    return dict(schema=1,normalization=NORMALIZATION,full_n6=full,rows=rows,stopped=stopped)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=float,default=480)
    args=parser.parse_args()
    print(json.dumps(run(args.budget),sort_keys=True,separators=(',',':'),allow_nan=False))
