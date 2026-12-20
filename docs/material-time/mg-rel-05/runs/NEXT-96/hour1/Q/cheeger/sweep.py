"""Cross-arm Fiedler sweep cuts on all passive REC05 and A4 cases."""
from itertools import combinations,product
from pathlib import Path
import csv
import hashlib
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]


def evaluate(edges,subset,degree):
    volume=int(degree[subset].sum())
    denom=min(volume,int(degree.sum())-volume)
    assert denom>0
    boundary=subset[edges[:,0]]!=subset[edges[:,1]]
    count=int(boundary.sum())
    return float(count/denom),count,denom,edges[boundary].tolist()


def sweep(edges,expected):
    n=int(edges.max())+1
    u,v=edges.T
    degree=np.bincount(edges.ravel())
    A=sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    q=sparse.diags(1/np.sqrt(degree))
    L=sparse.eye(n)-q@A@q
    vals,vecs=eigsh(L,k=4,sigma=-1e-7,which='LM',v0=np.sin(np.arange(n)+.1),tol=1e-11)
    assert abs(vals[1]/expected-1)<1e-6
    residual=float(np.max(np.linalg.norm(L@vecs-vecs*vals,axis=0)))
    assert residual<1e-9 and abs(vals[0])<1e-11
    sep=float(vals[2]/vals[1]-1)
    if sep<=max(1e-6,100*residual/vals[1]):
        return None,dict(gap=float(vals[1]),separation=sep,residual=residual,status='degenerate')
    f=vecs[:,1]/np.sqrt(degree)
    order=np.lexsort((np.arange(n),f))
    rank=np.empty(n,dtype=int);rank[order]=np.arange(n)
    # Each edge contributes to every prefix between its endpoint ranks.
    a,b=np.sort(np.stack([rank[u],rank[v]],axis=1),axis=1).T
    diff=np.bincount(a,minlength=n)-np.bincount(b,minlength=n)
    boundary=np.cumsum(diff)[:-1]
    volumes=np.cumsum(degree[order])[:-1]
    denom=np.minimum(volumes,degree.sum()-volumes)
    phi=boundary/denom
    eligible=np.diff(f[order])>1e-12*np.ptp(f)
    assert np.any(eligible)
    k=int(np.argmin(np.where(eligible,phi,np.inf)))
    subset=rank<=k
    if degree[subset].sum()>degree.sum()/2:subset=~subset
    value,count,vol,edges_cut=evaluate(edges,subset,degree)
    assert abs(value-phi[k])<1e-14 and count==boundary[k]
    assert vals[1]<=2*value+1e-10
    return subset,dict(gap=float(vals[1]),phi=value,count=count,volume=vol,
                       separation=sep,residual=residual,status='checked')


def overlap(a,b,degree):
    def jaccard(c):
        return degree[a&c].sum()/degree[a|c].sum()
    return float(max(jaccard(b),jaccard(~b)))


def main():
    rec=LAB/'recovery05'
    a4=LAB/'runs/NEXT-96/hour1/A/A4'
    cases=[('REC05',rec/'snapshots.npz',json.loads((rec/'observations.json').read_text()),32,['local_passive','far_passive']),
           ('A4',a4/'snapshots.npz',[json.loads(s) for s in (a4/'training.jsonl').read_text().splitlines()],8,['short_passive','middle_passive','far_passive'])]
    all_rows=[];cross=[];selected=[];errors=[]
    for name,file,records,n_history,arms in cases:
        index={(r['history'],r['root'],r['g'],r['arm']):r for r in records}
        with np.load(file,allow_pickle=False) as archive:
            for h,root in product(range(1,n_history+1),(0,1)):
                graphs={};cuts={};details={}
                for arm in arms:
                    record=index[h,root,5,arm]
                    edges=archive[f'h{h}_r{root}_g5_{arm}_edges']
                    assert hashlib.sha256(edges.tobytes()).hexdigest()==record['edges_sha256']
                    try:
                        cut,info=sweep(edges,record['gap'])
                        graphs[arm]=edges;cuts[arm]=cut;details[arm]=info
                        all_rows.append(dict(design=name,history=h,root=root,arm=arm,**info))
                    except (ArithmeticError,AssertionError) as err:
                        errors.append(dict(design=name,history=h,root=root,arm=arm,error=str(err)))
                for a,b in combinations(arms,2):
                    if a not in cuts or b not in cuts or cuts[a] is None or cuts[b] is None:continue
                    deg=np.bincount(graphs[a].ravel())
                    assert np.array_equal(deg,np.bincount(graphs[b].ravel()))
                    old,new=cuts[a],cuts[b]
                    # Cut A and cut B evaluated on both graphs.
                    aa,ab=evaluate(graphs[a],old,deg),evaluate(graphs[b],old,deg)
                    ba,bb=evaluate(graphs[a],new,deg),evaluate(graphs[b],new,deg)
                    for arm,val in [(a,aa),(a,ba),(b,ab),(b,bb)]:
                        assert details[arm]['gap']<=2*val[0]+1e-10
                    cross.append(dict(design=name,history=h,root=root,first=a,second=b,
                                      gap_ratio=details[b]['gap']/details[a]['gap'],
                                      first_cut_first_phi=aa[0],first_cut_second_phi=ab[0],
                                      second_cut_first_phi=ba[0],second_cut_second_phi=bb[0],
                                      first_boundary_first=aa[1],first_boundary_second=ab[1],
                                      second_boundary_first=ba[1],second_boundary_second=bb[1],
                                      first_mass=aa[2],second_mass=bb[2],overlap=overlap(old,new,deg)))
                    if (name=='REC05' and h in (12,20)) or name=='A4':
                        selected.append(dict(design=name,history=h,root=root,first=a,second=b,
                                             cut_a_vertices=np.flatnonzero(old).tolist(),cut_b_vertices=np.flatnonzero(new).tolist(),
                                             cut_a_first_edges=aa[3],cut_a_second_edges=ab[3],cut_b_first_edges=ba[3],cut_b_second_edges=bb[3]))
        print(name,len(all_rows),len(cross),len(errors),flush=True)
    for name,rows in [('sweep',all_rows),('cross',cross)]:
        keys=list(dict.fromkeys(k for r in rows for k in r))
        with (HERE/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(rows)
    with (HERE/'selected-cuts.json').open('w') as f:json.dump(selected,f,separators=(',',':'))
    summary={}
    for design,first,second in sorted({(x['design'],x['first'],x['second']) for x in cross}):
        rows=[x for x in cross if (x['design'],x['first'],x['second'])==(design,first,second)]
        result={}
        for key in ('gap_ratio','overlap'):
            vec=np.array([r[key] for r in rows])
            result[key]=dict(mean=float(np.mean(vec)),median=float(np.median(vec)))
        for key,a,b in [('same_first_cut_change','first_cut_second_phi','first_cut_first_phi'),
                        ('same_second_cut_change','second_cut_second_phi','second_cut_first_phi'),
                        ('each_own_cut_change','second_cut_second_phi','first_cut_first_phi')]:
            vec=np.array([r[a]/r[b] for r in rows])
            result[key]=dict(geomean=float(np.exp(np.log(vec).mean())),increase=int((vec>1+1e-12).sum()),decrease=int((vec<1-1e-12).sum()),ties=int((abs(vec-1)<=1e-12).sum()))
        result['root_pairs']=len(rows)
        result['far_own_nonbridge']=sum(r['second_boundary_second']>1 for r in rows)
        summary[f'{design}:{second}/{first}']=result
    (HERE/'summary.json').write_text(json.dumps(dict(graphs=len(all_rows),cross_pairs=len(cross),errors=errors,summary=summary),indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
