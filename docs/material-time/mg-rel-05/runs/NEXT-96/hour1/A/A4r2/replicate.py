"""Independent finite-range replication. Only the assigned 128 paired histories."""
from pathlib import Path
import json
import os
import sys
import time
import traceback
import numpy as np
from analysis import NS, BANDS, analyze

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A3/revision'))
from redesign import assess
from recheck import check
from evidence import LAB, dump, finish, hashes, sha
sys.path.insert(0,str(HERE.parent/'A2'))
from diagnose import spectrum
sys.path.insert(0,str(LAB/'review04'))
from check04 import Network, adj, gap

GENERATIONS=(3,5,6)


def advance(base,streams,owner,m):
    while len(base.edges)<m:
        i=int(streams[0].integers(len(base.edges)))
        draws=[stream.random() for stream in streams[1:]]
        birth=base.branch(i,*draws)[1]
        base.change(i,birth)
        if owner is not None:
            label=owner[i]
            owner[i]=owner[-1]
            owner.pop()
            owner.extend([-1]*6)
            owner[-1 if birth else -5]=label


def select(h,r):
    streams=[np.random.default_rng([NS,h,s]) for s in range(4)]
    base=Network(r)
    advance(base,streams,None,216)
    key=f'h{h}_r{r}_g3_control_'
    archive={key+'edges':np.asarray(base.edges,dtype='<i4'),key+'tags':np.asarray(base.tags(),dtype='<i4')}
    record=assess(archive,h,r)
    record['passed']=False
    ends={}
    if record['feasible']:
        record['checks']=dict(check(archive,record,True))
        record['passed']=10*record['span']<=record['Z0']
        for k in BANDS:
            target=[b for a,b in base.edges]
            for token in record[k+'_switches'].split():
                i,j=map(int,token.split('-'))
                target[i],target[j]=target[j],target[i]
            ends[k]=np.asarray(target)
    return record,(base,streams,ends)


def bridges(edges,n):
    links=[[] for _ in range(n)]
    for x,y in edges.tolist():
        links[x].append(y)
        links[y].append(x)
    order=[0]
    parent=[-1]*n
    tin=[-1]*n
    tin[0]=0
    low=tin.copy()
    stack=[(0,iter(links[0]))]
    while stack:
        x,it=stack[-1]
        y=next(it,None)
        if y is None:
            stack.pop()
            if x:
                p=parent[x]
                low[p]=min(low[p],low[x])
        elif tin[y]<0:
            parent[y]=x
            low[y]=tin[y]=len(order)
            order.append(y)
            stack.append((y,iter(links[y])))
        elif y!=parent[x]:
            low[x]=min(low[x],tin[y])
    assert len(order)==n
    volumes=list(map(len,links))
    b=s=0
    m=len(edges)
    for x in reversed(order[1:]):
        p=parent[x]
        v=volumes[x]
        if low[x]>tin[p]:
            b+=1
            s+=v*(2*m-v)
        volumes[p]+=v
    return b,s/(2*m**2),s+(2*m+1)*b


def measure(edges):
    n=int(edges.max())+1
    b,u,z=bridges(edges,n)
    # Check null mode explicitly by degree-weighted stochasticity and connected DFS.
    d=np.bincount(edges.ravel())
    assert d.min()>0 and d.sum()==2*len(edges)
    try:
        value,sep,residual,f,degree=spectrum(edges)
        assert np.array_equal(d,degree) and value>0
        solver='sparse_shift'
    except Exception:
        value,residual,_=gap(adj(edges,n))
        assert residual<1e-9 and value>0
        solver='block_inverse'
        sep=None
    return dict(B=b,U=u,Z=z,gap=value,residual=residual,separation=sep,solver=solver,
                edges_sha256=sha(edges.tobytes()))


def simulate(h,freeze):
    started=time.perf_counter()
    selections=[]
    states={}
    errors=[]
    for r in (0,1):
        try:
            choice,states[r]=select(h,r)
            selections.append(choice)
        except Exception:
            errors.append(dict(stage='select',root=r,trace=traceback.format_exc()))
    eligible=len(selections)==2 and all(x['passed'] for x in selections)
    measurements=[]
    selection_time=time.perf_counter()-started
    for r,(base,streams,ends) in states.items():
        owner=list(range(216))
        for g in GENERATIONS:
            try:
                advance(base,streams,owner,6**g)
                raw=np.asarray(base.edges,dtype='<i4')
                labels=np.asarray(owner)
                positions=np.flatnonzero(labels>=0)
                assert np.array_equal(np.sort(labels[positions]),np.arange(216))
                births=sha(bytes(base.bits))
                tags=sha(bytes(base.tags()))
                degree=np.bincount(raw.ravel())
                for k in ['control',*ends]:
                    edges=raw.copy()
                    if k!='control':
                        edges[positions,1]=ends[k][labels[positions]]
                        assert np.count_nonzero(edges!=raw)==20
                        assert np.array_equal(degree,np.bincount(edges.ravel()))
                    result=measure(edges)
                    if g==3:
                        choice=next(x for x in selections if x['root']==r)
                        assert result['Z']==choice['Z0' if k=='control' else k+'_Z']
                    measurements.append(dict(g=g,root=r,band=k,births_sha256=births,tags_sha256=tags,**result))
            except Exception:
                errors.append(dict(stage='measure',g=g,root=r,trace=traceback.format_exc()))
    return dict(h=h,namespace=NS,freeze_sha256=freeze,eligible=eligible,selection=selections,
                measurements=measurements,errors=errors,selection_seconds=selection_time,
                seconds=time.perf_counter()-started)


def load_or_run(h,freeze):
    folder=HERE/'history'
    folder.mkdir(exist_ok=True)
    file=folder/f'h{h:03d}.json'
    if file.exists():
        try:
            wrapped=json.loads(file.read_text())
            x=wrapped['record']
            assert x['h']==h and x['freeze_sha256']==freeze and x['namespace']==NS
            assert sha(json.dumps(x,sort_keys=True).encode())==wrapped['sha256']
            return x
        except Exception:
            os.replace(file,file.with_suffix('.bad-'+str(time.time_ns())))
    x=simulate(h,freeze)
    digest=sha(json.dumps(x,sort_keys=True).encode())
    dump(file,dict(record=x,sha256=digest))
    print(h,len(x['measurements']),x['eligible'],len(x['errors']),round(x['seconds'],2),flush=True)
    return x


def main():
    frozen=HERE/'FREEZE.sha256'
    source={name:digest for digest,name in (line.split(None,1) for line in frozen.read_text().splitlines())}
    assert source==hashes([LAB/k for k in source])
    source.update(hashes([frozen]))
    histories=[load_or_run(h,sha(frozen.read_bytes())) for h in range(1,129)]
    result=analyze(histories)
    dump(HERE/'analysis.json',result)
    files=['analysis.json']+[f'history/h{h:03d}.json' for h in range(1,129)]
    rows=[row for h in histories for row in h['measurements']]
    finish(__file__,source,files,dict(eligible=result['eligible'],measured=result['measured'],
            technical=result['technical'],decision=result['decision'],rows=len(rows),
            max_residual=max(x['residual'] for x in rows),fallback=sum(x['solver']=='block_inverse' for x in rows),
            total_seconds=sum(x['seconds'] for x in histories)),
           'Shared terminal lead ancestry, preserved degrees, independent witness audit and sparse residuals.',
           'Conditional matched geometry only. Technical errors and insufficient support preclude promotion.',
           'Independent replay, Q review. Blind validation remains withheld.',
           '1312375093 h1..128 streams 0..3, resampling h0 stream 8. Optimizer Random(5).')


if __name__=='__main__':
    main()
