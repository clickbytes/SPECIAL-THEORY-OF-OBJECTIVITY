"""Fresh coupled condition-specific identity null/parity/persistence calibration."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import sys
import traceback
import numpy as np
from scipy.stats import t,beta
HERE=Path(__file__).resolve().parent
LAB=HERE.parent/'next-decision-M-shuffle'
sys.path.insert(0,str(LAB))
from experiment import FreshTask,m,runner,rec,streams,diagnostics,arrayhash,digest,write
FAMILY=0x4d3341b1
N=32
CONDITIONS=(('null',0,50),('parity',0,100),('persistent',30,10))
ARMS=('identity','shuffle','age_shuffle')

@dataclass(frozen=True)
class IdentityTask(FreshTask):
    @property
    def model_word(self):
        q,a,b=(m.basis_points(v) for v in (self.q,self.a,self.b))
        return 10_000_000+2*((10001*q+a)*10001+b)+self.root

def grow(task,draw,levels,seq=None):
    graph=rec.Growth(task.root)
    events=np.empty(len(draw.slots),dtype=np.uint8)
    snapshots=[]
    for i,slot in enumerate(draw.slots):
        tag=graph.tags[slot]
        if seq is None:
            birth=1-tag if draw.inherit[i]>=task.q/100 and draw.innovate[i]<task.a/100 else tag
        else:
            birth=int(seq[i])
        events[i]=birth
        graph.step(draw,{i:birth})
        M=len(graph.edges)
        if M in levels:
            snapshots.append((M,np.asarray(graph.edges,dtype='<i4'),np.asarray(graph.tags,dtype=np.uint8)))
    return events,snapshots

def parent_indices(ages):
    parent=np.arange(1,len(ages)+1,dtype=np.int64)-ages
    assert np.all((parent>=0)&(parent<np.arange(1,len(ages)+1)))
    return parent

def history(h,folder):
    path=folder/f'h{h:03d}.json'
    rawpath=folder/f'h{h:03d}.npz'
    stamp=digest((HERE/'TARGET.sha256').read_bytes())
    if path.exists():
        r=json.loads(path.read_text())
        assert r['history']==h and r['freeze']==stamp and r['data_sha256']==digest(rawpath.read_bytes())
        return r
    rows=[]
    arrays={}
    for root in (0,1):
        dummy=IdentityTask(FAMILY,h,root,'identity')
        draw,accept,ages=streams(dummy,6)
        parent=parent_indices(ages)
        arrays[f'r{root}_slots']=draw.slots
        arrays[f'r{root}_ages']=ages
        targets=m.targets_through(6)
        levels={6**g for g in range(3,7)}
        for condition,q,eps in CONDITIONS:
            task=IdentityTask(FAMILY,h,root,'identity',q=q,a=eps,b=eps)
            try:
                events,snapshots=grow(task,draw,levels)
                seqs={'identity':events}
                strata={}
                for sh in ARMS[1:]:
                    match=IdentityTask(FAMILY,h,root,sh,'identity',q=q,a=eps,b=eps)
                    seqs[sh],strata[sh]=runner.make_matched_sequence(match,events,targets)
                if condition=='parity':
                    labels=np.r_[root,events]
                    assert np.all(events!=labels[parent])
                for arm,seq in seqs.items():
                    task=IdentityTask(FAMILY,h,root,arm,None if arm=='identity' else 'identity',q=q,a=eps,b=eps)
                    try:
                        s,graphs=(events,snapshots) if arm=='identity' else grow(task,draw,levels,seq)
                        assert np.array_equal(s,seq)
                        if root==1:
                            assert np.array_equal(s,1-arrays[f'r0_{condition}_{arm}_events'])
                        arrays[f'r{root}_{condition}_{arm}_events']=s
                        labels=np.r_[root,s].astype(np.int64)
                        counts=root+np.cumsum(6*s.astype(np.int64)-labels[parent])
                        row=dict(root=root,condition=condition,q=q,eps=eps,arm=arm,sequence_sha256=arrayhash(s),strata=strata.get(arm),levels={})
                        for M,edges,tags in graphs:
                            g=next(g for g in range(3,7) if M==6**g)
                            checkpoint=(M-1)//5
                            assert counts[checkpoint-1]==int(tags.sum())
                            info=dict(active_D=int(tags.sum()),birth_D=int(s[:checkpoint].sum()),
                                      parent_agreement=float(np.mean(s[:checkpoint]==labels[parent[:checkpoint]])),
                                      ordered_edges_sha256=arrayhash(edges),tags_sha256=arrayhash(tags))
                            if h==1 and g==3:
                                native=list(runner.growth(task,targets[:1],None if arm=='identity' else s[:checkpoint],detailed=False))[-1]
                                assert np.array_equal(native[1],edges) and np.array_equal(native[2],s[:checkpoint]) and np.array_equal(native[3],ages[:checkpoint])
                            if g>=5:
                                info['diagnostics']=diagnostics(task,g,edges,rank=False,audit=h==1)
                            row['levels'][str(g)]=info
                        rows.append(row)
                    except Exception:
                        rows.append(dict(root=root,condition=condition,arm=arm,error=traceback.format_exc()))
            except Exception:
                for arm in ARMS:
                    rows.append(dict(root=root,condition=condition,arm=arm,error=traceback.format_exc()))
    temp=rawpath.with_suffix('.tmp.npz')
    np.savez_compressed(temp,**arrays)
    temp.replace(rawpath)
    record=dict(family=FAMILY,history=h,freeze=stamp,rows=rows,data_sha256=digest(rawpath.read_bytes()))
    write(path,record)
    print('history',h,'valid',sum('error' not in row for row in rows),'of',len(rows),flush=True)
    return record

def benefits(record,g,tag='10'):
    idx={(r['root'],r['condition'],r['arm']):r for r in record['rows'] if 'error' not in r}
    values=[]
    for condition,_,_ in CONDITIONS:
        for sh in ARMS[1:]:
            for root in (0,1):
                a=idx.get((root,condition,'identity'))
                b=idx.get((root,condition,sh))
                if not a or not b:
                    return None
                a,b=(r['levels'][str(g)]['diagnostics'][tag] for r in (a,b))
                if a['status']!='COMPUTED' or b['status']!='COMPUTED':
                    return None
                values.append(b['F64']-a['F64'])
    return values

def analyze(records):
    out={}
    labels=[f'{condition}/{sh}/r{root}' for condition,_,_ in CONDITIONS for sh in ARMS[1:] for root in (0,1)]
    for g,tag in [(6,'10'),(5,'10'),(6,'base'),(5,'base')]:
        found=[(r['history'],benefits(r,g,tag)) for r in records]
        complete=[(h,x) for h,x in found if x is not None]
        n=len(complete)
        if n<2:
            continue
        x=np.array([v for h,v in complete])
        mean=x.mean(axis=0)
        width=t.ppf(1-.025/12,n-1)*x.std(axis=0,ddof=1)/np.sqrt(n)
        boot=x[np.random.default_rng([FAMILY,900,g,int(tag=='10')]).integers(n,size=(20000,n))].mean(axis=1)
        cells={}
        for i,k in enumerate(labels):
            lo,hi=mean[i]-width[i],mean[i]+width[i]
            if i<4:
                decision='inside' if lo>-.02 and hi<.02 else 'outside' if lo>.02 or hi<-.02 else 'unresolved'
            elif i<8:
                decision='negative' if hi<0 else 'positive_counterexample' if lo>0 else 'unresolved'
            else:
                decision='positive' if lo>0 else 'negative_counterexample' if hi<0 else 'unresolved'
            cells[k]=dict(mean=float(mean[i]),simultaneous_ci=[float(lo),float(hi)],pointwise_ci=np.quantile(boot[:,i],[.025,.975]).tolist())
            if g==6 and tag=='10':
                cells[k]['decision']=decision
        out[f'g{g}/{tag}']=dict(complete=n,ids=[h for h,x in complete],cells=cells,vectors=x.tolist(),
            feasibility95=[float(beta.ppf(.025,n,len(records)-n+1)),float(beta.ppf(.975,n+1,len(records)-n)) if n<len(records) else 1])
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[history(h,args.output) for h in range(1,N+1)]
    write(args.output/'summary.json',analyze(rows))
