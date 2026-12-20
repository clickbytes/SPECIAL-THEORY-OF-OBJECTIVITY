"""Independent forward reconstruction and iterative undirected low-link cut totals."""
from pathlib import Path
import numpy as np


def solve(edges,n):
    adj = [[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    assert sum(map(len,adj))==2*len(edges)
    seen = [-1]*n
    parent = [-1]*n
    low = [0]*n
    cursor = [0]*n
    volume = [len(row) for row in adj]
    seen[0]=0
    count=1
    stack=[0]
    b,s=0,0
    while stack:
        u=stack[-1]
        if cursor[u]<len(adj[u]):
            v=adj[u][cursor[u]]
            cursor[u]+=1
            if seen[v]<0:
                parent[v]=u
                seen[v]=low[v]=count
                count+=1
                stack.append(v)
            elif v!=parent[u]:
                low[u]=min(low[u],seen[v])
        else:
            stack.pop()
            v=parent[u]
            if v!=-1:
                if low[u]>seen[v]:
                    b+=1
                    s+=volume[u]*(2*len(edges)-volume[u])
                volume[v]+=volume[u]
                low[v]=min(low[v],low[u])
    assert count==n and volume[0]==2*len(edges)
    return b,s


def expand(u,v,n,tag):
    if tag:
        return [(u,n),(n,n+1),(n+1,n+3),(n,n+2),(n+2,n+3),(n+3,v)]
    return [(u,n),(n,v),(n,n+1),(n+1,n+2),(n+2,n+3),(n+3,n+1)]


def untreated(edges,tags,draws):
    # Independent adjacency by directed edge tuples, unaffected by slot relabeling.
    slots,inherit,innovate,neighbor=draws
    stars=[set() for _ in range(174)]
    label={}
    def add(edge,y):
        for v in edge: stars[v].add(edge)
        label[edge]=y
    for edge,y in zip(edges,tags): add(edge,y)
    births=[]
    for j,i in enumerate(slots):
        u,v=edges[i]
        y=label.pop((u,v))
        stars[u].remove((u,v))
        stars[v].remove((u,v))
        if inherit[j]>=.5:
            if innovate[j]<.25:
                y=1-y
            else:
                adjacent=sorted(stars[u]|stars[v])
                y=label[adjacent[int(neighbor[j]*len(adjacent))]]
        births.append(y)
        edges[i]=edges[-1]
        edges.pop()
        patch=expand(u,v,len(stars),y)
        stars.extend(set() for _ in range(4))
        for edge in patch:
            add(edge,y)
            edges.append(edge)
    return births


def check(archive,h,root,draws,births,contracted):
    prefix=f'h{h}_r{root}_g3_'
    slots=draws[0].tolist()
    actual=untreated([tuple(e) for e in archive[prefix+'control_edges'].tolist()],
                     archive[prefix+'control_tags'].tolist(),draws)
    assert actual==births.tolist()
    for arm,name in enumerate(('local_passive','far_passive')):
        edges=archive[prefix+name+'_edges'].tolist()
        n=174
        for i,y in zip(slots,actual):
            u,v=edges[i]
            edges[i]=edges[-1]
            edges.pop()
            edges.extend(expand(u,v,n,y))
            n+=4
            if len(edges) in (46656,279936):
                generation=0 if len(edges)==46656 else 1
                assert list(solve(edges,n))==contracted[generation,2*arm:2*arm+2].tolist()
