"""Audit all shuffle strata and selected independent bridge/rank replays."""
import argparse
from pathlib import Path
import json
import sys
import numpy as np
from scipy.sparse import diags,eye
from scipy.sparse.linalg import eigsh
from experiment import FreshTask,KERNELS,SHUFFLES,HERE,m,digest,arrayhash
from analysis import records

def age_check(slots):
    births=[0]
    ages=[]
    for i,slot in enumerate(slots,1):
        assert 0<=slot<len(births)
        ages.append(i-births[slot])
        births[slot]=births[-1]
        births.pop()
        births.extend([i]*6)
    return np.asarray(ages,dtype=np.int64)

def independent_modes(task,g,A,d,masks,row):
    native=row.get('rank16',{})
    if native.get('status')!='COMPUTED':
        return 'NATIVE_UNVERIFIED'
    n=len(d)
    L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
    vals,V=eigsh(L,k=30,which='LM',sigma=-1e-6,tol=1e-11,ncv=80,
                 v0=m.rng(task,990+g,diagnostic=True).normal(size=n))
    ix=np.argsort(vals)
    vals,V=vals[ix],V[:,ix]
    null=np.sqrt(d/d.sum())
    residual=np.linalg.norm(L@V-V*vals,axis=0)
    assert abs(vals[0])<1e-10 and abs(abs(null@V[:,0])-1)<1e-8 and residual.max()<1e-8
    for start in row['starts']:
        old=np.asarray(start['eigenvalues'])
        assert abs(old[0])<1e-10 and old[1]>0 and max(start['residuals'])<=1e-8
        np.testing.assert_allclose(vals[1:17],old[1:17],rtol=1e-5,atol=1e-9)
    tol=max(1e-12,1e-5*vals[16],10*residual.max())
    rank=int(np.searchsorted(vals,vals[16]+tol,side='right')-1)
    if rank>=len(vals)-1 or rank!=native['rank']:
        return 'INDEPENDENT_CLUSTER_UNRESOLVED'
    diag=(V[:,1:rank+1]**2).sum(axis=1)
    share=diag[masks[64]].sum()/rank
    pr=rank**2/(n*np.dot(diag,diag))
    np.testing.assert_allclose([share,pr],[native['trap_share']['64'],native['PR']],rtol=1e-5,atol=1e-6)
    assert native['overlap']>=1-1e-5
    return 'INDEPENDENT_CHECKED'

def replay_graphs(task,row,slots,sequence):
    edges=[(0,1)]
    n=2
    out=[]
    for i,(slot,birth) in enumerate(zip(slots,sequence),1):
        edge=edges[slot]
        edges[slot]=edges[-1]
        edges.pop()
        patch,n=m.mg4.run.insert(edge,m.TD.patch(int(birth)),n)
        edges.extend(patch)
        if len(edges) not in (7776,46656,279936):
            continue
        g={7776:5,46656:6,279936:7}[len(edges)]
        level=row['levels'][str(g)]
        raw=np.asarray(edges,dtype='<i4')
        assert level['ordered_edges_sha256']==arrayhash(raw)
        perturb=m.mg4.run.core.Perturbation(raw,n,m.rng(task,10+g,diagnostic=True))
        for fraction in (0.,.02,.1):
            info=perturb.advance(fraction)
            if fraction==.02:
                continue
            tag='10' if fraction else 'base'
            saved=level['diagnostics'][tag]
            assert saved['perturbation']==info
            if saved['status']!='COMPUTED':
                continue
            A,d=m.mg4.run.core.adjacency(perturb.edges,n)
            metrics,masks=m.mg4.run.core.bridges(A,d)
            assert metrics['F64']==saved['F64'] and metrics['F16']==saved['F16']
            assert metrics['count']==saved['bridge_count']
            assert m.mg4.run.hash_edges(perturb.edges)==saved['graph_sha256']
            if 'rank16' in saved:
                out.append((g,tag,independent_modes(task,g,A,d,masks,saved)))
    return out

def audit(folder,family):
    histories=records(folder,family)
    mode_checks=[]
    sequences=0
    strata=0
    rank_counts={}
    selected=(1,histories[-1]['history'])
    for record in histories:
        h=record['history']
        gmax=record['gmax']
        with np.load(folder/f'h{h:03d}.npz',allow_pickle=False) as data:
            for r in (0,1):
                slots=data[f'r{r}_slots']
                ages=data[f'r{r}_ages']
                assert np.array_equal(age_check(slots),ages)
                assert np.all(slots==np.asarray([int(x) for x in slots]))
                rows={(row['rule'],row['arm']):row for row in record['rows'] if row['root']==r}
                assert len(rows)==9
                for rule in KERNELS:
                    if 'error' in rows[rule,rule]:
                        continue
                    source=data[f'r{r}_{rule}_{rule}_events']
                    for arm in (rule,*SHUFFLES):
                        row=rows[rule,arm]
                        if 'error' in row:
                            continue
                        seq=data[f'r{r}_{rule}_{arm}_events']
                        assert np.all((seq==0)|(seq==1)) and len(seq)==len(source)==len(slots)
                        assert arrayhash(seq)==row['sequence_sha256']
                        start=0
                        audit_strata=[]
                        for g in range(3,gmax+1):
                            stop=(6**g-1)//5
                            assert int(seq[:stop].sum())==row['levels'][str(g)]['birth_D']
                            assert seq[start:stop].sum()==source[start:stop].sum()
                            if arm in SHUFFLES:
                                group=np.zeros(stop-start,dtype=int) if arm=='shuffle' else np.array([int(a).bit_length()-1 for a in ages[start:stop]])
                                for age in sorted(set(group)):
                                    mask=group==age
                                    ss,tt=seq[start:stop][mask],source[start:stop][mask]
                                    assert len(ss)==len(tt) and ss.sum()==tt.sum()
                                    audit_strata.append(dict(start=start,stop=stop,age_bin='all' if arm=='shuffle' else str(age),count=int(mask.sum()),
                                                            D_count=int(ss.sum()),changed=int(np.count_nonzero(ss!=tt))))
                                    strata+=1
                            start=stop
                        if arm in SHUFFLES:
                            assert audit_strata==row['strata']
                        sequences+=1
                        for level in row['levels'].values():
                            for d in level.get('diagnostics',{}).values():
                                if 'rank16' in d:
                                    status=d['rank16']['status']
                                    rank_counts[status]=rank_counts.get(status,0)+1
                                    if status=='COMPUTED':
                                        assert d['rank16']['overlap']>=1-1e-5
                                        assert all(max(x['residuals'])<=1e-8 for x in d['starts'])
                        if h in selected:
                            task=FreshTask(family,h,r,rule if arm==rule else arm,None if arm==rule else rule)
                            for g,tag,status in replay_graphs(task,row,slots,seq):
                                mode_checks.append(dict(history=h,root=r,rule=rule,arm=arm,g=g,tag=tag,status=status))
    out=dict(histories=len(histories),sequences=sequences,strata=strata,rank_counts=rank_counts,
             independent_graph_replays=list(selected),mode_checks=mode_checks)
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,required=True)
    parser.add_argument('--family',type=lambda x:int(x,0),required=True)
    args=parser.parse_args()
    audit(args.folder,args.family)
