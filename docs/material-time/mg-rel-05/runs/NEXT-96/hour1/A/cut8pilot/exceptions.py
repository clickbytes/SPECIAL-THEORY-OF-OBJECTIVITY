"""Numerical audit of selected g6 reversals using direct native replay."""
from validate_cross import HERE,Draws,Growth,adj,gap,json,np,digest
from deduction.transport.bridges import cut_volumes


def decomposition(edges):
    """Compare exact bridge slots, endpoints and components after removing all bridges."""
    from scipy.sparse.csgraph import connected_components
    n=int(edges.max())+1
    links=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges.tolist()):
        links[u].append((i,v))
        links[v].append((i,u))
    parent=[None]*n
    tin=[-1]*n
    tin[0]=0
    low=tin.copy()
    clock=1
    bridges=[]
    stack=[(0,iter(links[0]))]
    while stack:
        u,it=stack[-1]
        item=next(it,None)
        if item is None:
            stack.pop()
            if u:
                i,v=parent[u]
                low[v]=min(low[v],low[u])
                if low[u]>tin[v]:
                    bridges.append((i,min(u,v),max(u,v)))
            continue
        i,v=item
        if tin[v]==-1:
            parent[v]=(i,u)
            tin[v]=low[v]=clock
            clock+=1
            stack.append((v,iter(links[v])))
        elif parent[u]!=(i,v):
            low[u]=min(low[u],tin[v])
    keep=np.ones(len(edges),dtype=bool)
    keep[[i for i,u,v in bridges]]=False
    count,labels=connected_components(adj(edges[keep],n),directed=False)
    assert count==len(bridges)+1 and clock==n
    return sorted(bridges),labels.tolist()


def evaluate(h,root):
    record=json.loads((HERE/f'h{h:02d}.json').read_text())
    selected=next(x for x in record['selections'] if x['root']==root)
    by={x['arm']:x for x in record['rows'] if x['g']==6 and x['root']==root}
    rng=[np.random.Generator(np.random.PCG64([0x4e394138,h,s])) for s in range(4)]
    draws=Draws(np.array([rng[0].integers(1+5*i) for i in range(9331)]),*(s.random(9331) for s in rng[1:]))
    base=Growth(root)
    base.grow(draws,6)
    result=dict(history=h,root=root)
    profiles=[]
    for k in ('low','high'):
        net=Growth(root)
        net.grow(draws,3)
        for i,j in selected['witness'][k]['switches']:
            (a,b),(c,d)=net.edges[i],net.edges[j]
            net.edges[i],net.edges[j]=(a,d),(c,b)
        net.reindex(174)
        net.grow(draws,6,base.births)
        e=np.asarray(net.edges,dtype='<i4')
        target=by[k]
        assert digest(e.tobytes())==target['edges_sha256']
        profiles.append(decomposition(e))
        cuts=cut_volumes(e)
        assert len(cuts)==target['B'] and sum((x+1)*(2*len(e)+1-x) for x in cuts)==target['Z']
        value,residual,n=gap(adj(e,int(e.max())+1))
        error=abs(value/target['gap']-1)
        assert error<1e-7
        u,v=target['volume'],target['other']
        result[k]=dict(gap=value,error=error,residual=residual,iterations=n,B=target['B'],Z=target['Z'],
                       crossings=target['crossing'],rayleigh=target['crossing']*(u+v)/(u*v),
                       profile=target['profile'])
    result['ratio']=result['high']['gap']/result['low']['gap']
    result['equal_profile']=result['high']['profile']==result['low']['profile']
    result['equal_exact_decomposition']=profiles[0]==profiles[1]
    assert result['equal_exact_decomposition']==result['equal_profile']
    assert result['ratio']<1
    print(h,root,result['ratio'],result['equal_profile'],flush=True)
    return result


if __name__=='__main__':
    rows=[evaluate(h,r) for h,r in ((3,0),(10,0),(10,1))]
    path=HERE/'reversals.json'
    text=json.dumps(rows,indent=2,sort_keys=True)+'\n'
    if path.exists():
        previous=json.loads(path.read_text())
        assert all(all(x[k]==v for k,v in old.items()) for x,old in zip(rows,previous,strict=True))
        if path.read_text()!=text:
            path.with_suffix('.tmp').write_text(text)
            path.with_suffix('.tmp').replace(path)
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)
