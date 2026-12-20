"""Archived REC05 exceptions. No growth and no outcome-based sample changes."""
import csv
from collections import deque
from pathlib import Path
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A1'))
from evidence import BASE, LAB, dump, finish, inputs, json, sha, verify

TRANSPORT=LAB/'deduction/transport'
sys.path.insert(0,str(TRANSPORT))
from certificate import inertia


def spectrum(edges):
    d=np.bincount(edges.ravel()).astype(float)
    root=np.sqrt(d)
    u,v=edges.T
    adjacency=sparse.csr_matrix((1/(root[u]*root[v]),(u,v)),shape=(len(d),)*2)
    L=sparse.eye(len(d))-adjacency-adjacency.T
    val,vec=eigsh(L,k=4,sigma=-1e-7,v0=np.sin(np.arange(len(d))+.1))
    err=np.linalg.norm(L@vec-vec*val,axis=0)
    assert max(err)<1e-9 and abs(val[0])<1e-12
    # Isolated eigenspace required for one-vector summaries. Stop at numerical ties.
    cluster=vec[:,1:][:,val[1:]-val[1]<=max(1e-6*val[1],100*max(err))]
    if cluster.shape[1]!=1:
        raise ValueError('Unresolved cluster requires a subspace readout')
    f=cluster[:,0]/root
    assert abs(d@f)/np.linalg.norm(root)<1e-10
    return val[1],val[2]/val[1]-1,err[1],f,d


def graph(edges):
    links=[[] for _ in range(int(edges.max())+1)]
    for i,(u,v) in enumerate(edges.tolist()):
        links[u].append((v,i))
        links[v].append((u,i))
    return links


def map_cuts(links,d,f,gap):
    """Tarjan low links, subtree stationary volumes and direct projections."""
    n=len(links)
    tin=[-1]*n
    tin[0]=0
    low=tin.copy()
    order=[0]
    parent=[(-1,-1)]*n
    stack=[(0,iter(links[0]))]
    mass=d*f*f
    avg=d*f
    vol=d.astype(int).tolist()
    total=sum(vol)
    cuts={}
    while stack:
        u,it=stack[-1]
        item=next(it,None)
        if item is None:
            stack.pop()
            if u==0:
                break
            p,i=parent[u]
            if low[u]>tin[p]:
                assert abs((f[u]-f[p])-gap*avg[u])<1e-10
                s=vol[u]
                overlap=avg[u]**2*total/(s*(total-s))
                cuts[i]=(u if s<=total//2 else p,min(s,total-s),
                         mass[u] if s<=total//2 else 1-mass[u],overlap)
            low[p]=min(low[p],low[u])
            vol[p]+=vol[u]
            mass[p]+=mass[u]
            avg[p]+=avg[u]
            continue
        v,i=item
        if tin[v]==-1:
            parent[v]=(u,i)
            tin[v]=low[v]=len(order)
            order.append(v)
            stack.append((v,iter(links[v])))
        elif i!=parent[u][1]:
            low[u]=min(low[u],tin[v])
    assert len(order)==n and vol[0]==total and abs(mass[0]-1)<1e-10
    return cuts


def alternate(links,x,y,skip):
    """Shortest bypass after removing this edge. Return empty string for a bridge."""
    queue=deque([(x,0)])
    seen={x}
    while queue:
        v,k=queue.popleft()
        for w,i in links[v]:
            if i==skip or w in seen:
                continue
            if w==y:
                return k+1
            seen.add(w)
            queue.append((w,k+1))
    return ''


def ancestry(slots,births):
    labels=list(range(216))
    for k,b in zip(slots[43:],births[43:],strict=True):
        source=labels[k]
        labels[k]=labels[-1]
        labels.pop()
        labels.extend([-1]*6)
        labels[-1 if b else -5]=source
    assert sorted(x for x in labels if x>=0)==list(range(216))
    return labels


def run():
    source=inputs(*verify('A1','pairs.csv'),BASE/'observations.json',TRANSPORT/'certificate.py',
                  TRANSPORT/'certificate.json',TRANSPORT/'rec05-levels.csv')
    levels={(int(x['history']),int(x['root']),int(x['g']),x['arm']):x
            for x in csv.DictReader((TRANSPORT/'rec05-levels.csv').read_text().splitlines())}
    blocks={}
    for x in json.loads((BASE/'observations.json').read_text()):
        if x['history'] in (12,20) and x['arm']=='local' and x['g']==3:
            blocks[x['history'],x['root']]={i:r['block'] for r in x['switch_info']['switches'] for i in r['slots']}
    rows=list(csv.DictReader((HERE.parent/'A1/pairs.csv').read_text().splitlines()))
    summary=[]
    maps=[]
    details=[]
    passive=[]
    cert=json.loads((TRANSPORT/'certificate.json').read_text())
    checks=0
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for record in rows:
            arm=record['arm']
            if arm=='control':
                continue
            h,r,g=[int(record[k]) for k in ('history','root','g')]
            key=record['graph']
            edges=archive[key+'_edges']
            assert sha(edges.tobytes())==record['edges_sha256']
            expected=levels[h,r,g,arm]
            below=''
            if h==12 and r==1:
                c=cert[key]
                # Reverse labeling changes tie breaks in exact minimum-degree elimination.
                below=inertia(int(edges.max())-edges,*c['threshold'])['below']
                assert below==c['below']==(1 if arm.startswith('local') else 2)
                checks+=1
            lam,sep,res,f,d=spectrum(edges)
            assert abs(lam/float(expected['gap'])-1)<1e-7
            links=graph(edges)
            cuts=map_cuts(links,d,f,lam)
            u,v=edges.T
            energy=(f[u]-f[v])**2/lam
            assert abs(energy.sum()-1)<1e-8
            M=len(edges)
            U=sum(s*(2*M-s) for _,s,_,_ in cuts.values())/(2*M**2)
            assert abs(U-float(expected['unavoidable']))<1e-11
            assert abs(len(cuts)/M-float(expected['bridge_fraction']))<1e-12
            largest=max(cuts,key=lambda i:cuts[i][1])
            peak=max(cuts,key=lambda i:cuts[i][3])
            assert abs(cuts[largest][1]/(2*M)-float(expected['largest']))<1e-12
            for i,(x,s,mass,projection) in sorted(cuts.items()):
                maps.append(dict(graph=key,slot=i,smaller_side_endpoint=x,volume=s,
                                 mode_mass=f'{mass:.10g}',cut_projection2=f'{projection:.10g}'))
            labels=ancestry(archive[key+'_slots'],archive[key+'_births'])
            block=blocks[h,r]
            idx=[i for i,j in enumerate(labels) if j in block]
            assert len(idx)==20
            hot=int(np.argmax(energy))
            for i in sorted(set(idx+[hot])):
                x,y=map(int,edges[i])
                length=alternate(links,x,y,i)
                assert (length=='')==(i in cuts)
                details.append(dict(graph=key,slot=i,x=x,y=y,g3_slot=labels[i] if i in idx else '',
                    block=block.get(labels[i],''),peak=int(i==hot),alternate=length,
                    shortest_cycle=length+1 if length else '',energy_fraction=energy[i]))
            summary.append(dict(graph=key,gap=lam,relative_separation=sep,residual=res,
                exact_below=below,B=len(cuts),U=U,cycle_rank=M-len(d)+1,
                largest_fraction=cuts[largest][1]/(2*M),largest_slot=largest,
                best_cut_slot=peak,best_cut_projection2=cuts[peak][3],
                bridge_energy=energy[list(cuts)].sum(),peak_slot=hot,
                peak_energy=energy[hot],changed_bridge_count=sum(i in cuts for i in idx),
                changed_energy=energy[idx].sum(),mode_effective_vertices=1/np.sum((d*f**2)**2)))
            if arm=='local_passive':
                old,base,short,degree,marked=edges,f,lam,d,idx
            elif arm=='far_passive':
                assert marked==idx and np.array_equal(degree,d)
                assert np.array_equal(np.where((edges!=old).any(axis=1))[0],idx)
                inner=base@(d*f)
                if inner<0:
                    inner=-inner
                    f=-f
                assert inner>1e-6
                def mix(e):
                    x,y=e.T
                    return (base[x]-base[y])*(f[x]-f[y])
                parts=(mix(edges)-mix(old))/(inner*short)
                by_block=[sum(parts[i] for i in idx if block[labels[i]]==k) for k in range(5)]
                assert abs(sum(by_block)-(lam/short-1))<1e-8
                passive.append(dict(history=h,root=r,g=g,ratio=lam/short,projector_overlap=inner**2,
                                    **{f'block_{k}':v for k,v in enumerate(by_block)}))
    assert checks==12 and len(summary)==48 and len(passive)==12
    outputs={'cuts.csv':summary,'bridge-sides.csv':maps,'bypasses.csv':details,'passive.csv':passive}
    for path,rows in outputs.items():
        dump(HERE/path,rows)
    finish(__file__,source,outputs,dict(graphs=len(summary),bridges=len(maps),certified_pairs=checks//2,
           passive_pairs=len(passive),min_relative_separation=min(x['relative_separation'] for x in summary),
           max_residual=max(x['residual'] for x in summary)),
           'Reverse-label exact congruence, independent low links and direct edge-deletion BFS, modal flux and block sum identities.',
           'Selected cases only. Gap order exact for h12 D. Modal summaries are FP64, block terms are signed identities, not independent intervention effects.',
           'Review A2. A3 also requires B1.')


if __name__=='__main__':
    run()
