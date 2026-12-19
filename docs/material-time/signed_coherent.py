"""Finite cubic graph Hamiltonians with local signed switching amplitudes."""
import argparse
from collections import Counter, deque
from functools import lru_cache
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

from coherent_selection import graph_info, neighbors, relabel_graph
from coherent_size import canonicalize, entropy, validate_graph, B_VALUES
from relational_exact import enumerate_graphs, metrics


NAMES=('U','C','E','G')


@lru_cache(maxsize=100000)
def triangle_parity(graph):
    tripled=sum((graph[i]&graph[j]).bit_count() for i in range(len(graph))
                for j in neighbors(graph[i]) if j>i)
    assert tripled%3==0
    return (tripled//3)%2


def signed_moves(graph):
    counts={}
    for b, mask in enumerate(graph):
        for c in neighbors(mask):
            central_sign=(-1)**((graph[b]&graph[c]).bit_count())
            for a in neighbors(graph[b]&~(1<<c)):
                for d in neighbors(graph[c]&~(1<<b)):
                    if a==d or graph[a]&(1<<c) or graph[b]&(1<<d):
                        continue
                    changed=list(graph)
                    for i,j in ((a,b),(c,d),(a,c),(b,d)):
                        changed[i]^=1<<j
                        changed[j]^=1<<i
                    target=tuple(changed)
                    assert (graph[b]&graph[c]).bit_count()==(target[b]&target[c]).bit_count()
                    assert bool(graph[a]&(1<<d))==bool(target[a]&(1<<d))
                    values=counts.setdefault(target,[0,0,0])
                    values[0]+=1
                    values[1]+=central_sign
                    values[2]+=-1 if graph[a]&(1<<d) else 1
    old=triangle_parity(graph)
    result={}
    for target, values in counts.items():
        assert all(v%2==0 for v in values)
        u,c,e=(v//2 for v in values)
        g=u*(-1)**(old+triangle_parity(target))
        result[target]=(u,c,e,g)
    return result


def signed_aggregate(graph,key):
    hits={}
    for new,values in signed_moves(graph).items():
        target=key(new)
        weights=hits.setdefault(target,[0]*4)
        for i,v in enumerate(values):
            weights[i]+=v
    return {k:tuple(v) for k,v in hits.items()}


def make_operators(graphs,mult,key,deadline,verify_relabel=True):
    ids={g:i for i,g in enumerate(graphs)}
    rows=[]
    cols=[]
    weights=[[] for _ in NAMES]
    for i,graph in enumerate(graphs):
        if i%16==0 and time.monotonic()>deadline:
            raise TimeoutError(f'operator build: {i}/{len(graphs)} rows')
        hits=signed_aggregate(graph,key)
        if verify_relabel:
            n=len(graph)
            relabel=[(n-1-j+3)%n for j in range(n)]
            g2=relabel_graph(graph,relabel)
            assert signed_aggregate(g2,key)==hits
        for target,values in hits.items():
            j=ids[target]
            rows.append(i)
            cols.append(j)
            for w,value in zip(weights,values):
                w.append(value)
    raw={name:coo_matrix((w,(rows,cols)),shape=(len(graphs),len(graphs)),dtype=np.int64).tocsr()
         for name,w in zip(NAMES,weights)}
    exact_Q=diags(np.array(mult,dtype=np.int64))
    scale=diags(np.sqrt(mult))
    inverse=diags(1/np.sqrt(mult))
    normalized={}
    cancellations={}
    for name,C in raw.items():
        flux=exact_Q@C
        diff=flux-flux.T
        assert max(abs(diff.data),default=0)==0
        A=(scale@C@inverse).tocsr()
        assert max(abs((A-A.T).data),default=0)<=1e-11
        normalized[name]=A
        lost=raw['U']-abs(C)
        assert min(lost.data,default=0)>=0
        cancellations[name]=dict(entries_with_magnitude_loss=int(np.count_nonzero(lost.data)),
                                 total_magnitude_loss=int(lost.sum()),negative_entries=int(np.count_nonzero(C.data<0)))
    D=np.asarray(raw['U'].sum(axis=1)).ravel()
    parity=np.array([(-1)**triangle_parity(g) for g in graphs],dtype=np.int64)
    G=diags(parity)
    assert max(abs((G@raw['U']@G-raw['G']).data),default=0)==0
    return raw,normalized,D,cancellations


def projector(H):
    values,vectors=np.linalg.eigh(H.toarray() if hasattr(H,'toarray') else H)
    rank=int(np.count_nonzero(values-values[0]<=1e-8))
    sub=vectors[:,:rank]
    residual=float(np.max(np.linalg.norm(H@sub-sub*values[:rank],axis=0)))
    assert residual<=1e-8
    p=np.sum(sub*sub,axis=1)/rank
    assert abs(p.sum()-1)<=1e-10 and p.min()>=0
    return p,values,dict(energy=float(values[0]),rank=rank,
                         gap=float(values[rank]-values[0]) if rank<len(values) else None,residual=residual)


def quotient(reference,deadline):
    n=reference['n']
    canonicalize.cache_clear()
    triangle_parity.cache_clear()
    info=reference['graph_classes']
    graphs=[tuple(g['graph']) for g in info]
    mult=np.array([g['labeled_count'] for g in info],dtype=float)
    raw,mats,D,loss=make_operators(graphs,mult,lambda g:canonicalize(g)[0],deadline)
    assert all(D[i]==info[i]['move_degree'] for i in range(len(graphs)))
    F=np.array([g['F'] for g in info])
    d=np.array([g['distance'] for g in info])
    dia=np.array([g['diameter'] for g in info])
    c=np.array([g['conductance'] for g in info])
    rows=[]
    for b,old in zip(B_VALUES,reference['records']):
        assert b==old['b']
        if time.monotonic()>deadline:
            raise TimeoutError(f'n={n} quotient spectra')
        records={}
        pU=None
        valsU=None
        for name in NAMES:
            H=diags(D-b*F)-mats[name]
            p,vals,diag=projector(H)
            if name=='U':
                pU,valsU=p,vals
                error=float(max(abs(p-old['models']['L']['graph_probability'])))
                assert error<=1e-8
                diag['parent_probability_error']=error
            if name=='G':
                error=float(max(abs(p-pU)))
                energy_error=float(max(abs(vals-valsU)))
                assert error<=1e-8 and energy_error<=1e-8
                diag['gauge_probability_error']=error
                diag['gauge_spectrum_error']=energy_error
            h,hl,deficit=entropy(p,mult)
            order=np.argsort(-p,kind='stable')
            records[name]={**diag,'graph_probability':p.tolist(),'top_class':int(order[0]),
                           'margin':float(p[order[0]]-p[order[1]]),'TV_unsigned':float(abs(p-pU).sum()/2),
                           'mean_distance':float(p@d),'mean_diameter':float(p@dia),
                           'mean_conductance':float(p@c),'mean_F':float(p@F),'mean_move_degree':float(p@D),
                           'class_entropy':h,'label_entropy':hl,'label_entropy_deficit':deficit}
        rows.append(dict(b=b,models=records))
    return dict(n=n,graph_classes=len(graphs),labelled_count=int(sum(g['labeled_count'] for g in info)),
                cancellations=loss,records=rows)


def balance_witness(A):
    signs={}
    parents={}
    n=A.shape[0]
    for root in range(n):
        if root in signs:
            continue
        signs[root]=1
        parents[root]=None
        pending=deque([root])
        while pending:
            i=pending.popleft()
            for j,w in zip(A.indices[A.indptr[i]:A.indptr[i+1]],A.data[A.indptr[i]:A.indptr[i+1]]):
                if w==0:
                    continue
                edge=1 if w>0 else -1
                if j not in signs:
                    signs[j]=signs[i]*edge
                    parents[j]=i
                    pending.append(j)
                elif signs[j]!=signs[i]*edge:
                    def ancestors(v):
                        chain=[]
                        while v is not None:
                            chain.append(int(v))
                            v=parents[v]
                        return chain
                    left,right=ancestors(i),ancestors(j)
                    join=next(v for v in left if v in right)
                    cycle=left[:left.index(join)+1]+right[:right.index(join)][::-1]+[int(i)]
                    product=math_sign_product(A,cycle)
                    assert product==-1
                    return dict(balanced=False,conflict=[int(i),int(j)],cycle=cycle,cycle_sign=product)
    return dict(balanced=True)


def math_sign_product(A,cycle):
    product=1
    for i,j in zip(cycle,cycle[1:]):
        weight=A[i,j]
        assert weight!=0
        product*=1 if weight>0 else -1
    return product


def full_control(n,deadline,quotient_row):
    triangle_parity.cache_clear()
    graphs=sorted(g for g in enumerate_graphs(n,3) if metrics(g,3) is not None)
    assert len(graphs)=={6:70,8:19320}[n]
    raw,mats,D,loss=make_operators(graphs,np.ones(len(graphs)),lambda g:g,deadline,verify_relabel=False)
    # Full matrices are built in independent individual-graph basis, with no canonicalization.
    for name in NAMES:
        check=balance_witness(raw[name])
        for k in ('entries_with_magnitude_loss','total_magnitude_loss','negative_entries'):
            assert loss[name][k]%2==0
            loss[name][k]//=2  # unordered full edges, unlike oriented quotient entry counts
        loss[name].update(check)
        if not check['balanced']:
            loss[name]['cycle_graphs']=[list(graphs[i]) for i in check['cycle']]
    assert loss['G']['balanced'] and loss['G']['total_magnitude_loss']==0
    F=np.array([metrics(g,3)[0]/3 for g in graphs])
    rng=np.random.default_rng(20261219)
    initial=rng.normal(size=len(graphs))
    rows=[]
    for b in (B_VALUES if n==6 else (0,4)):
        row=dict(b=b,models={})
        for name in NAMES:
            if time.monotonic()>deadline:
                return dict(n=n,states=len(graphs),cancellations=loss,records=rows,stopped=f'b={b},name={name}')
            H=diags(D-b*F)-mats[name]
            if n==6:
                p,values,result=projector(H)
            else:
                try:
                    values,vectors=eigsh(H,k=4,which='SA',v0=initial,tol=1e-12,maxiter=3000)
                except ArpackNoConvergence as exc:
                    row['models'][name]={'blocked':str(exc)}
                    continue
                idx=np.argsort(values)
                values,vectors=values[idx],vectors[:,idx]
                residual=float(max(np.linalg.norm(H@vectors-vectors*values,axis=0)))
                assert residual<=1e-8
                result=dict(energy=float(values[0]),ritz_values=values.tolist(),residual=residual)
            q=next(r for r in quotient_row['records'] if r['b']==b)['models'][name]
            result['invariant_energy']=q['energy']
            result['energy_minus_invariant']=result['energy']-q['energy']
            assert result['energy_minus_invariant']<=1e-8
            if name=='G' and 'U' in row['models'] and 'energy' in row['models']['U']:
                assert abs(result['energy']-row['models']['U']['energy'])<=1e-8
            row['models'][name]=result
        rows.append(row)
    return dict(n=n,states=len(graphs),cancellations=loss,records=rows,stopped=None)


def n6_reference():
    graphs=sorted(g for g in enumerate_graphs(6,3) if metrics(g,3) is not None)
    classes=Counter(canonicalize(g)[0] for g in graphs)
    info=[graph_info(g,count) for g,count in sorted(classes.items())]
    # Match the parent graph-only selection rows under our canonical labelling.
    source=json.loads(Path(__file__).with_name('coherent-selection-results.json').read_text())
    old=next(r for r in source['rows'] if r['n']==6 and not r['joint'])
    ids={canonicalize(tuple(g['graph']))[0]:i for i,g in enumerate(old['graph_classes'])}
    mapping=[ids[tuple(g['graph'])] for g in info]
    records=[dict(b=r['b'],models={'L':{'graph_probability':[r['models']['L']['graph_probability'][i] for i in mapping]}}) for r in old['records']]
    return dict(n=6,graph_classes=info,records=records)


def run(budget):
    deadline=time.monotonic()+budget
    source=json.loads(Path(__file__).with_name('coherent-size-results.json').read_text())
    rows=[]
    full=[]
    stopped=None
    try:
        q6=quotient(n6_reference(),deadline)
        full.append(full_control(6,deadline,q6))
        print('n=6 full control complete',file=sys.stderr,flush=True)
        for old in source['rows']:
            t=time.monotonic()
            q=quotient(old,deadline)
            rows.append(q)
            print(f'n={q["n"]} quotient complete in {time.monotonic()-t:.3f}s',file=sys.stderr,flush=True)
            if q['n']==8:
                t=time.monotonic()
                full.append(full_control(8,deadline,q))
                print(f'n=8 full control complete in {time.monotonic()-t:.3f}s',file=sys.stderr,flush=True)
    except TimeoutError as exc:
        stopped=str(exc)
    return dict(schema=1,rows=rows,full_controls=full,stopped=stopped)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=float,default=480)
    print(json.dumps(run(parser.parse_args().budget),sort_keys=True,separators=(',',':'),allow_nan=False))
