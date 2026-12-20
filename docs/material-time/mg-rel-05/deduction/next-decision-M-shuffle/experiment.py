"""Fresh mechanistic shuffle comparison with native slot and perturbation semantics."""
import argparse
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.sparse import diags,eye
HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import mechanisms as m
import runner
from recovery01 import experiment as rec
KERNELS=('candidate','balanced','identity')
SHUFFLES=('shuffle','age_shuffle')
PILOT=0x4d334191
VALIDATION=0x4d334192

@dataclass(frozen=True)
class FreshTask:
    family:int
    history:int
    root:int
    kernel:str
    match_kernel:str|None=None
    q:int=50
    a:int=25
    b:int=25
    grammar:str='TD'
    schedule:str='uniform_edge'
    initial_graph:str='single_edge'
    @property
    def model_word(self):
        return 10_000_000+2*((10001*5000+2500)*10001+2500)+self.root

def digest(value):
    return hashlib.sha256(value).hexdigest()

def arrayhash(value):
    return digest(np.ascontiguousarray(value).tobytes())

def streams(task,gmax):
    count=(6**gmax-1)//5
    er=m.rng(task,0)
    slots=np.array([er.integers(1+5*i) for i in range(count)],dtype=np.int32)
    branch=m.rng(task,1).random((count,2))
    draw=rec.Draws(slots,branch[:,0],branch[:,1],m.rng(task,2).random(count))
    accept=m.rng(task,3).random(count)
    ages=np.empty(count,dtype=np.int64)
    births=[0]
    for i,slot in enumerate(slots,1):
        ages[i-1]=i-births[slot]
        births[slot]=births[-1]
        births.pop()
        births.extend([i]*6)
    return draw,accept,ages

def grow(task,draw,accept,levels,sequence=None):
    g=rec.Growth(task.root)
    snapshots=[]
    events=np.empty(len(draw.slots),dtype=np.uint8)
    for i,slot in enumerate(draw.slots):
        tag=g.tags[slot]
        birth=tag
        if sequence is not None:
            birth=int(sequence[i])
        elif draw.inherit[i]>=.5:
            if draw.innovate[i]<.25:
                birth=1-tag
            elif task.kernel!='identity':
                edge=g.edges[slot]
                near=sorted((g.incident[edge[0]]|g.incident[edge[1]])-{slot},key=g.edges.__getitem__)
                if near:
                    other=near[int(draw.neighbor[i]*len(near))]
                    oe=g.edges[other]
                    k=len(g.incident[oe[0]])+len(g.incident[oe[1]])-2
                    if accept[i]<m.acceptance(task.kernel,len(near),k):
                        birth=g.tags[other]
        events[i]=birth
        g.step(draw,{i:birth})
        M=len(g.edges)
        if M in levels:
            edges=np.asarray(g.edges,dtype='<i4')
            tags=np.asarray(g.tags,dtype=np.uint8)
            snapshots.append((M,edges,tags))
    return events,snapshots

def bridge_scan(edges,n):
    # Independent linear-time low-link traversal and union of smaller sides.
    adj=[[] for _ in range(n)]
    for u,v in edges.tolist():
        adj[u].append(v)
        adj[v].append(u)
    visit=[-1]*n
    low=[-1]*n
    parent=[-1]*n
    order=[0]
    visit[0]=low[0]=0
    stack=[(0,iter(adj[0]))]
    size=[1]*n
    cuts=[]
    while stack:
        u,it=stack[-1]
        v=next(it,None)
        if v is not None:
            if v==parent[u]:
                continue
            if visit[v]<0:
                parent[v]=u
                visit[v]=low[v]=len(order)
                order.append(v)
                stack.append((v,iter(adj[v])))
            else:
                low[u]=min(low[u],visit[v])
        else:
            stack.pop()
            p=parent[u]
            if p>=0:
                if low[u]>visit[p]:
                    cuts.append((visit[u],size[u]))
                low[p]=min(low[p],low[u])
                size[p]+=size[u]
    assert len(order)==n
    masks={}
    for cutoff in (16,64,256):
        diff=np.zeros(n+1,dtype=np.int64)
        for start,count in cuts:
            if count<=n-count and count<=cutoff:
                diff[start]+=1; diff[start+count]-=1
            elif n-count<count and n-count<=cutoff:
                diff[0]+=1; diff[start]-=1; diff[start+count]+=1; diff[n]-=1
        mask=np.zeros(n,dtype=bool)
        mask[np.asarray(order,dtype=int)]=np.cumsum(diff[:-1])>0
        masks[cutoff]=mask
    return masks,len(cuts)

def diagnostics(task,g,edges,rank=False,audit=False):
    n=2+4*(len(edges)-1)//5
    degree=np.bincount(edges.ravel(),minlength=n)
    pert=m.mg4.run.core.Perturbation(edges,n,m.rng(task,10+g,diagnostic=True))
    out={}
    for frac in (0.,.02,.1):
        info=pert.advance(frac)
        if frac==.02:
            intermediate=info
            continue
        tag='10' if frac else 'base'
        row=dict(perturbation=info,status='COMPUTED' if info['reached'] else 'BLOCKED')
        if frac:
            row['intermediate']=intermediate
        if info['reached']:
            raw=np.asarray(pert.edges,dtype='<i4')
            assert np.array_equal(np.bincount(raw.ravel(),minlength=n),degree)
            masks,count=bridge_scan(raw,n)
            row.update(n=n,graph_sha256=m.mg4.run.hash_edges(raw),bridge_count=count,
                       F16=int(masks[16].sum())/n,F64=int(masks[64].sum())/n,F256=int(masks[256].sum())/n)
            if audit or rank and frac:
                A,d=m.mg4.run.core.adjacency(raw,n)
                ref,refmask=m.mg4.run.core.bridges(A,d)
                assert ref['count']==count and np.array_equal(refmask[64],masks[64])
                assert np.array_equal(refmask[16],masks[16])
            if rank and frac:
                runner.configure(task)
                L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
                modes=m.mg4.run.core.projectors(L,A,d,refmask,task.model_word,task.history,g)
                row['rank16']=modes.get('16',dict(status='UNVERIFIED',reason=modes.get('reason')))
                row['mode_solver']=modes.get('solver')
                row['starts']=modes.get('starts')
        out[tag]=row
    return out

def write(path,obj):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n')
    tmp.replace(path)

def history(family,h,gmax,rank_g,folder,audit=False,freeze_name="FREEZE.sha256"):
    path=folder/f'h{h:03d}.json'
    rawpath=folder/f'h{h:03d}.npz'
    stamp=digest((HERE/freeze_name).read_bytes())
    if path.exists():
        r=json.loads(path.read_text())
        assert (r['family'],r['history'],r['gmax'],r['rank_g'],r['freeze'])==(family,h,gmax,rank_g,stamp)
        assert r['data_sha256']==digest(rawpath.read_bytes())
        return r
    rows=[]
    arrays={}
    for r in (0,1):
        task=FreshTask(family,h,r,'candidate')
        draw,accept,ages=streams(task,gmax)
        arrays[f'r{r}_slots']=draw.slots
        arrays[f'r{r}_ages']=ages
        targets=m.targets_through(gmax)
        levels={6**g for g in range(3,gmax+1)}
        for rule in KERNELS:
            source_task=FreshTask(family,h,r,rule)
            try:
                events,snapshots=grow(source_task,draw,accept,levels)
                seqs={rule:events}
                strata={}
                for sh in SHUFFLES:
                    task=FreshTask(family,h,r,sh,rule)
                    seqs[sh],strata[sh]=runner.make_matched_sequence(task,events,targets)
                for sh,seq in seqs.items():
                    task=FreshTask(family,h,r,rule if sh==rule else sh,None if sh==rule else rule)
                    try:
                        s,graphs=(events,snapshots) if sh==rule else grow(task,draw,accept,levels,seq)
                        assert np.array_equal(s,seq)
                        key=f'r{r}_{rule}_{sh}'
                        arrays[key+'_events']=s
                        row=dict(root=r,rule=rule,arm=sh,sequence_sha256=arrayhash(s),strata=strata.get(sh),levels={})
                        for M,edges,tags in graphs:
                            g=next(g for g in range(3,gmax+1) if M==6**g)
                            checkpoint=(M-1)//5
                            counts=dict(active_D=int(tags.sum()),birth_D=int(s[:checkpoint].sum()),ordered_edges_sha256=arrayhash(edges),tags_sha256=arrayhash(tags))
                            if audit and g==3:
                                native=list(runner.growth(task,targets[:1],None if sh==rule else s[:checkpoint],detailed=False))[-1]
                                assert np.array_equal(native[1],edges) and np.array_equal(native[2],s[:checkpoint]) and np.array_equal(native[3],ages[:checkpoint])
                            if g>=5:
                                counts['diagnostics']=diagnostics(task,g,edges,rank=(g==rank_g),audit=audit)
                            row['levels'][str(g)]=counts
                        rows.append(row)
                    except Exception:
                        rows.append(dict(root=r,rule=rule,arm=sh,error=traceback.format_exc()))
            except Exception:
                for sh in (rule,*SHUFFLES):
                    rows.append(dict(root=r,rule=rule,arm=sh,error=traceback.format_exc()))
    temp=rawpath.with_suffix('.tmp.npz')
    np.savez_compressed(temp,**arrays)
    temp.replace(rawpath)
    record=dict(family=family,history=h,gmax=gmax,rank_g=rank_g,freeze=stamp,rows=rows,data_sha256=digest(rawpath.read_bytes()))
    write(path,record)
    print('history',h,'valid',sum('error' not in row for row in rows),'of',len(rows),flush=True)
    return record

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--family',type=lambda x:int(x,0),required=True)
    parser.add_argument('--count',type=int,required=True)
    parser.add_argument('--gmax',type=int,default=6)
    parser.add_argument('--rank-g',type=int,default=0)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--freeze',default='FREEZE.sha256')
    parser.add_argument('--g7-first',type=int,default=0)
    parser.add_argument('--rank-first',type=int,default=0)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    for h in range(1,args.count+1):
        history(args.family,h,7 if h<=args.g7_first else args.gmax,
                args.rank_g if not args.rank_first or h<=args.rank_first else 0,args.output,h==1,args.freeze)
