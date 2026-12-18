"""Finite reversible register model, not physical quantum spacetime."""
import json, math
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from relational_organization import random_edges,torus

def graph_entries():
    n=128
    yield "ring",[(i,(i+1)%n) for i in range(n)]
    yield "torus",torus([8,16])[0].edges
    yield "random4",random_edges(n,4,np.random.default_rng(20261218))

def gate(rows,u,v,typ):
    if typ=="swap":rows[u],rows[v]=rows[v],rows[u]
    else: rows[v]^=rows[u]

def linear_extension(parents,rng):
    succ=[[] for _ in parents]; indeg=[len(p) for p in parents]
    for v,p in enumerate(parents):
        for u in p:succ[u].append(v)
    avail=[i for i,d in enumerate(indeg) if d==0]; result=[]
    while avail:
        i=int(rng.integers(len(avail)));u=avail[i];avail[i]=avail[-1];avail.pop();result.append(u)
        for v in succ[u]:
            indeg[v]-=1
            if indeg[v]==0:avail.append(v)
    assert len(result)==len(parents)
    return result

def apply(events,order,n):
    c=[1<<i for i in range(n)];s=c.copy();p=c.copy()
    for i in order:
        u,v=events[i];gate(c,u,v,"cnot");gate(s,u,v,"swap")
        p[u]=p[v]=p[u]|p[v]
    return c,s,p

def measure(c,s,p,depth,ticks,dist,j):
    n=len(p); maxsrc=[0]*n
    max_row=0
    for i,x in enumerate(p):
        assert c[i]&~x==0 and s[i]&~x==0
        while x:
            b=x&-x;k=b.bit_length()-1;x^=b
            d=int(dist[i,k]);maxsrc[k]=max(maxsrc[k],d);max_row=max(max_row,d)
            assert d<=depth[i]
    return dict(sweeps=j/(n/2),mean_potential=float(np.mean([x.bit_count() for x in p])),
                mean_cnot=float(np.mean([x.bit_count() for x in c])),mean_swap=float(np.mean([x.bit_count() for x in s])),
                max_graph_dist=max_row,source_max_dist=maxsrc,max_depth=max(depth),
                local_tick_cv=float(np.std(ticks)/np.mean(ticks)),cnot_single_bit_weight=sum(x&1!=0 for x in c),
                swap_single_bit_weight=sum(x&1!=0 for x in s))

def run_cell(name,edges,seed):
    n=128
    u,v=zip(*edges)
    A=csr_matrix((np.ones(2*len(edges)),(list(u)+list(v),list(v)+list(u))),shape=(n,n))
    D=shortest_path(A,unweighted=True,directed=False)
    rng=np.random.default_rng(np.random.SeedSequence([20261219,seed,len(edges)]))
    rows=[1<<i for i in range(n)];c=rows.copy();s=rows.copy();p=rows.copy()
    events=[];parents=[];nearest=[-1]*n;ancestor=[];depth=[0]*n;ticks=[0]*n;result=[]
    for i in range(8*n//2):
        u,v=edges[int(rng.integers(len(edges)))]
        if rng.integers(2):u,v=v,u
        events.append((u,v))
        prior=sorted({x for x in [nearest[u],nearest[v]] if x>=0});parents.append(prior)
        q=0
        for x in prior:q|=(1<<x)|ancestor[x]
        ancestor.append(q);nearest[u]=nearest[v]=i
        gate(c,u,v,"cnot");gate(s,u,v,"swap");p[u]=p[v]=p[u]|p[v]
        depth[u]=depth[v]=max(depth[u],depth[v])+1;ticks[u]+=1;ticks[v]+=1
        if i+1 in [16,64,128,256,512]:result.append(measure(c,s,p,depth,ticks,D,i+1))
    # independent random topological orders
    order_tests=[]
    for j in range(2):
        order=linear_extension(parents,np.random.default_rng(np.random.SeedSequence([20261220,seed,j])))
        cc,ss,pp=apply(events,order,n);order_tests.append((cc,ss,pp)==(c,s,p))
    for u,v in reversed(events):
        gate(c,u,v,"cnot");gate(s,u,v,"swap")
    return dict(graph=name,seed=seed,records=result,comparable_pair_fraction=sum(x.bit_count() for x in ancestor)/math.comb(len(events),2),
                height=max(depth),linear_extension_equal=order_tests,reverse_cnot_identity=c==rows,reverse_swap_identity=s==rows)

def run():
    return dict(schema=1,cases=[run_cell(name,e,r) for name,e in graph_entries() for r in range(8)])

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
