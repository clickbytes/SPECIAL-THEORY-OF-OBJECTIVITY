"""Fresh exploratory pilot of exact length-matched crossings. No blind pool."""
import hashlib
import itertools
from pathlib import Path
import sys
import traceback
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'cut8'))
from cancel import Context,bank,blocks,join
sys.path.insert(0,str(HERE.parent/'A4r2'))
from replicate import Network,advance,measure
from evidence import LAB,dump,finish,sha,hashes,json

NS=1312375096


def profile(edges,measurement):
    n=int(edges.max())+1
    links=[[] for _ in range(n)]
    for i,(a,b) in enumerate(edges.tolist()):
        links[a].append((i,b))
        links[b].append((i,a))
    order=[0]
    parent=[None]*n
    tin=[-1]*n
    tin[0]=0
    end=[0]*n
    boundary=[0]*n
    stack=[(0,iter(links[0]))]
    while stack:
        x,it=stack[-1]
        item=next(it,None)
        if item is None:
            end[x]=len(order)
            stack.pop()
            continue
        i,y=item
        if tin[y]<0:
            parent[y]=(i,x)
            tin[y]=len(order)
            order.append(y)
            stack.append((y,iter(links[y])))
        elif parent[x]!=(i,y) and tin[y]<tin[x]:
            boundary[x]+=1
            boundary[y]-=1
    assert len(order)==n
    sizes=list(map(len,links))
    vertices=np.array(order,dtype='<i4')
    entries=[]
    z=0
    for v in reversed(order[1:]):
        i,p=parent[v]
        if boundary[v]==0:
            digest=sha(np.sort(vertices[tin[v]:end[v]]).tobytes())
            entries.append((i,min(p,v),max(p,v),sizes[v],digest))
            z+=(sizes[v]+1)*(2*len(edges)+1-sizes[v])
        sizes[p]+=sizes[v]
        boundary[p]+=boundary[v]
    assert len(entries)==measurement['B'] and z==measurement['Z']
    return sha(json.dumps(sorted(entries)).encode())


def select(h,r):
    streams=[np.random.default_rng([NS,h,s]) for s in range(4)]
    base=Network(r)
    advance(base,streams,None,216)
    edges=np.asarray(base.edges,dtype='<i4')
    tags=np.asarray(base.tags(),dtype='i1')
    cuts=bank(edges)
    if not cuts or cuts[0][0]!=1:
        return dict(root=r,error='no_first_mode'),None
    mode,phi,cut=cuts[0]
    ctx=Context(edges)
    prepared=blocks(ctx,edges,32*NS+h,r,'far',2)
    stats,w=join(ctx,edges,tags,cut,prepared)
    info=dict(root=r,phi=phi,search=prepared[0],joins=stats,witness=w)
    ends={}
    if w:
        assert min(w['low']['lengths'])>=10
        for arm in ('low','high'):
            v=edges[:,1].copy()
            for i,j in w[arm]['switches']:
                v[i],v[j]=v[j],v[i]
            ends[arm]=v
    return info,(base,streams,ends,cut.tolist())


def evaluate(info,state,rows):
    base,streams,ends,sides=state
    owner=list(range(216))
    counts={}
    for g in (3,5,6):
        while len(base.edges)<6**g:
            i=int(streams[0].integers(len(base.edges)))
            sides.extend([sides[base.edges[i][0]]]*4)
            birth=base.branch(i,*(s.random() for s in streams[1:]))[1]
            base.change(i,birth)
            label=owner[i]
            owner[i]=owner[-1]
            owner.pop()
            owner.extend([-1]*6)
            owner[-1 if birth else -5]=label
        raw=np.array(base.edges,dtype='<i4')
        labels=np.array(owner)
        idx=np.flatnonzero(labels>=0)
        assert np.array_equal(np.sort(labels[idx]),np.arange(216))
        cut=np.array(sides,dtype=bool)
        degree=np.bincount(raw.ravel())
        volume=int(degree[cut].sum())
        for arm in ['control',*ends]:
            edges=raw.copy()
            if arm!='control':
                edges[idx,1]=ends[arm][labels[idx]]
                assert np.count_nonzero(edges!=raw)==8
            assert np.array_equal(np.bincount(edges.ravel()),degree)
            crossing=int(np.count_nonzero(cut[edges[:,0]]!=cut[edges[:,1]]))
            if g==3:
                counts[arm]=crossing
                if arm!='control':
                    assert crossing==info['witness'][arm]['crossing']
            assert crossing==counts[arm] and len(cut)==len(degree)
            measurement=measure(edges)
            rows.append(dict(root=info['root'],g=g,arm=arm,volume=volume,other=2*len(edges)-volume,
                             crossing=crossing,conductance=crossing/min(volume,2*len(edges)-volume),
                             profile=profile(edges,measurement),cut=sha(cut.tobytes()),
                             tags=sha(bytes(base.tags())),births=sha(bytes(base.bits)),**measurement))


def run(h,freeze):
    path=HERE/f'h{h:02d}.json'
    if path.exists():
        record=json.loads(path.read_text())
        assert record['freeze']==freeze and record['history']==h
        return record
    selections=[]
    states={}
    rows=[]
    errors=[]
    for r in range(2):
        try:
            item,states[r]=select(h,r)
            selections.append(item)
        except Exception:
            errors.append(traceback.format_exc())
    for item in selections:
        state=states[item['root']]
        if state is not None:
            try:
                evaluate(item,state,rows)
            except Exception:
                errors.append(traceback.format_exc())
    record=dict(history=h,freeze=freeze,selections=selections,rows=rows,errors=errors,
                complete=len(rows)==18 and not errors)
    dump(path,record)
    print(h,len(rows),len(errors),flush=True)
    return record


def summarize(records):
    ok=[x for x in records if x['complete']]
    n=len(ok)
    result=dict(complete=n,incomplete=[x['history'] for x in records if not x['complete']],
                technical=[x['history'] for x in records if x['errors']],table=[])
    if not n:
        return result
    rng=np.random.default_rng([NS,0,8])
    draws=rng.integers(n,size=(20000,n))
    signs=np.array(list(itertools.product((-1,1),repeat=n)))
    ps=[]
    for g in (3,5,6):
        observations=[]
        for rec in ok:
            graph={(row['root'],row['arm']):row for row in rec['rows'] if row['g']==g}
            values=[]
            for r in (0,1):
                a,b=graph[r,'high'],graph[r,'low']
                assert a['volume']==b['volume'] and a['cut']==b['cut'] and a['crossing']>b['crossing']
                values.append([np.log(a['gap']/b['gap']),np.log(a['conductance']/b['conductance']),
                               a['U']-b['U'],a['Z']-b['Z'],int(a['profile']==b['profile'])])
            observations.append(values)
        data=np.asarray(observations)
        paired=data.mean(axis=1)
        entry=dict(g=g,delta_U=float(paired[:,2].mean()),delta_Z=float(paired[:,3].mean()),
                   equal_profiles=int(data[:,:,4].sum()))
        for j,k in enumerate(('gap','conductance')):
            x=paired[:,j]
            entry[k]=dict(estimate=float(np.exp(x.mean())),roots=np.exp(data[:,:,j].mean(axis=0)).tolist(),
                          positive=int(sum(x>0)),negative=int(sum(x<0)),ties=int(sum(x==0)),
                          interval95=np.exp(np.percentile(x[draws].mean(axis=1),[2.5,97.5])).tolist())
        x=paired[:,0]
        ps.append(float((abs(signs@x)>=abs(x.sum())-1e-14).mean()))
        entry['raw_p']=ps[-1]
        result['table'].append(entry)
    adjusted=0.
    for j,k in enumerate(np.argsort(ps)):
        adjusted=max(adjusted,min(1.,(3-j)*ps[k]))
        result['table'][k]['holm_p']=adjusted
    result['directions']=[row['gap']['estimate']>1 for row in result['table']] if n==16 else None
    return result


def main():
    frozen=HERE/'FREEZE.sha256'
    src={k:d for d,k in (line.split(None,1) for line in frozen.read_text().splitlines())}
    assert src==hashes([LAB/k for k in src])
    src.update(hashes([frozen]))
    records=[run(h,sha(frozen.read_bytes())) for h in range(1,17)]
    summary=summarize(records)
    dump(HERE/'analysis.json',summary)
    outputs=['analysis.json']+[f'h{h:02d}.json' for h in range(1,17)]
    finish(__file__,src,outputs,dict(complete=summary['complete'],incomplete=summary['incomplete'],
           technical=summary['technical'],graphs=sum(len(x['rows']) for x in records)),
           'Witness legality and distances. Exact degree, boundary and inherited volume checks. Independent bridge volume agreement.',
           'Exploratory 16-pair crossing pilot only. Complete support required for direction checks.',
           'Q reviews. No further release.', '1312375096 h1..16 streams 0..3, resampling h0 stream 8. Archived proposal family with fresh indices.')


if __name__=='__main__':
    main()
