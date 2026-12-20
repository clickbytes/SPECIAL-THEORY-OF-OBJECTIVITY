"""Exact integer lower bound on internal Dirichlet pole; numerical bracket audit."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import tempfile

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, splu, LinearOperator

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import (cases,digest,switched,Growth,draws_for,reduce_modules,assemble,old_mode,
                   block_scores,MOTIFS,UNIT,ARCHIVE)
# Independent native long-double dynamic inertia, with v3 near-pole guards.
sys.path.insert(0,str(ARCHIVE.parent/"C/reduction-audit"))
from pivot import BlockReducer,Q


def interior_operator(edges,nold):
    n=int(edges.max())+1
    u,v=edges.T
    adjacency=coo_matrix((np.ones(2*len(edges),dtype=np.int64),
                          (np.r_[u,v],np.r_[v,u])),shape=(n,n)).tocsc()
    degree=np.bincount(edges.ravel()).astype(np.int64)
    L=diags(degree,format="csc",dtype=np.int64)-adjacency
    return L[nold:,nold:].tocsc(),degree[nold:]


def certified_pole(edges,nold):
    L,d=interior_operator(edges,nold)
    solver=splu(L.astype(float))
    torsion=solver.solve(d.astype(float))
    assert np.all(np.isfinite(torsion)) and np.min(torsion)>0
    scaled=np.rint(torsion*2**30)
    assert np.max(scaled)*np.max(d)<2**61 and np.min(scaled)>0
    w=scaled.astype("<i8")
    numerator=L@w
    denominator=d*w
    assert np.all(numerator>0) and np.all(denominator>0)
    q=2**40
    p=min((int(x)*q)//int(y) for x,y in zip(numerator,denominator))
    assert p>0 and all(q*int(x)>=p*int(y) for x,y in zip(numerator,denominator))
    root=np.sqrt(d)
    n=len(d)
    def inverse(x):
        return root*solver.solve(root*x)
    norm=diags(1/root)@L@diags(1/root)
    inv=LinearOperator((n,n),matvec=inverse,dtype=float)
    values,vectors=eigsh(inv,k=1,which="LA",v0=np.ones(n))
    exact_estimate=float(1/values[0])
    residual=float(np.linalg.norm(norm@vectors[:,0]-exact_estimate*vectors[:,0]))
    assert residual<min(1e-10,1e-5*exact_estimate)
    assert p/q<=exact_estimate*(1+1e-8)
    return dict(pole_p=int(p),pole_q=q,pole_bound=p/q,pole_estimate=exact_estimate,
                pole_residual=residual,torsion_sha256=hashlib.sha256(w.tobytes()).hexdigest())


def guarded_second(matrix):
    value=float(eigh(matrix,eigvals_only=True,subset_by_index=[1,1])[0])
    guard=256*len(matrix)*np.finfo(float).eps*float(np.max(np.sum(abs(matrix),axis=1)))
    return value,guard


def bracket(K,H,J,delta,harmonic,quadratic):
    lo,hi=0.,min(delta*(1-1e-6),harmonic)
    for _ in range(36):
        mid=(lo+hi)/2
        value,guard=guarded_second(K-mid*H-mid*mid/(1-mid/delta)*J)
        if value>guard:
            lo=mid
        else:
            hi=mid
    assert lo>0
    # Guard the inequality on the actual stored lower endpoint.
    value,guard=guarded_second(K-lo*H-lo*lo/(1-lo/delta)*J)
    assert value>guard
    upper=quadratic*(1+1e-5)
    method="quadratic"
    if upper>=delta:
        method="harmonic"
    else:
        u,g=guarded_second(K-upper*H-upper*upper*J)
        if u>=-g:
            method="harmonic"
    if method=="harmonic":
        upper=harmonic*(1+1e-5)
    assert upper>lo
    return dict(lower=lo,upper=upper,upper_method=method,
                relative_width=(upper-lo)/lo,lower_margin=float(value/guard))


def controls():
    for kind in (0,1):
        raw=np.array(MOTIFS[kind],dtype="<i4")
        pole=certified_pole(raw,2)
        L,d=interior_operator(raw,2)
        exact=eigh(L.toarray().astype(float),np.diag(d.astype(float)),eigvals_only=True)[0]
        assert pole["pole_bound"]<=exact and abs(pole["pole_estimate"]/exact-1)<1e-10
        # A compact chain with three old vertices (two modules) gives a positive gap.
        old=np.array([(0,1),(1,2)])
        from modes import reduce_patch
        matrices=np.stack([reduce_patch(np.tile(UNIT,(6,1,1,1)),kind)]*2)
        K,H,J=assemble(old,matrices,3)
        from modes import gap,quadratic_gap
        h=gap(K,H)[0]
        q=quadratic_gap(K,H,J,h)
        limits=bracket(K,H,J,pole["pole_bound"],h,q)
        full=np.vstack([np.asarray([(x if x<2 else x+1,y if y<2 else y+1) for x,y in MOTIFS[kind]]),
                        np.asarray([(1 if x==0 else 2 if x==1 else x+5,1 if y==0 else 2 if y==1 else y+5) for x,y in MOTIFS[kind]])])
        n=int(full.max())+1
        L=np.zeros((n,n))
        d=np.bincount(full.ravel()).astype(float)
        for u,v in full:
            L[u,u]+=1;L[v,v]+=1;L[u,v]-=1;L[v,u]-=1
        exact_gap=eigh(L,np.diag(d),eigvals_only=True)[1]
        assert limits["lower"]<exact_gap<limits["upper"]
    return True


def run_cases():
    controls()
    prior={}
    with (HERE.parent/"next-decision-G-modes/arms.csv").open() as f:
        for row in csv.DictReader(f):
            prior[row["cohort"],int(row["history"]),int(row["root"]),row["arm"]]=row
    output=[]
    with tempfile.TemporaryDirectory() as temp:
        reducer=BlockReducer(Q/"elimination.cpp",temp)
        for cohort,h,root,ns,edits,index,_ in cases():
            draws=draws_for(ns,h)
            control=Growth(root);control.grow(draws,3)
            initial=np.asarray(control.edges,dtype="<i4")
            assert digest(initial.tobytes())==index[root,3,"control"]["edges_sha256"]
            control.grow(draws,5)
            raw=np.asarray(control.edges,dtype="<i4")
            assert digest(raw.tobytes())==index[root,5,"control"]["edges_sha256"]
            pole=certified_pole(raw,len(set(initial.ravel())))
            modules=reduce_modules(draws.slots,control.births)
            for arm,edit in edits.items():
                edges=switched(initial,edit)
                K0,H0,cluster=old_mode(edges)
                values,(K,H,J,v)=block_scores(edges,modules,K0,H0,cluster,5)
                before=prior[cohort,h,root,arm]
                assert abs(values["harmonic"]/float(before["harmonic5"])-1)<1e-9
                assert abs(values["quadratic"]/float(before["quadratic5"])-1)<1e-9
                limits=bracket(K,H,J,pole["pole_bound"],values["harmonic"],values["quadratic"])
                low,pl=reducer.count(draws.slots,np.asarray(control.births),43,edges,limits["lower"])
                high,ph=reducer.count(draws.slots,np.asarray(control.births),43,edges,limits["upper"])
                exact=float(index[root,5,arm]["gap"])
                admitted=low==1 and high is not None and high>=2 and limits["lower"]<=exact<=limits["upper"]
                output.append(dict(cohort=cohort,history=h,root=root,arm=arm,**pole,**limits,
                                   harmonic=values["harmonic"],quadratic=values["quadratic"],gap5=exact,
                                   lower_count=low,upper_count=high,minimum_pivot=min(pl,ph),admitted=bool(admitted)))
    assert len(output)==832
    return output


def summary(rows):
    out={}
    for cohort in ("A4r2","cut8pilot"):
        sample=[r for r in rows if r["cohort"]==cohort]
        widths=np.array([r["relative_width"] for r in sample])
        out[cohort]=dict(arms=len(sample),admitted=sum(r["admitted"] for r in sample),
                         quadratic_upper=sum(r["upper_method"]=="quadratic" for r in sample),
                         quadratic_beyond_bound=sum(r["quadratic"]>=r["pole_bound"] for r in sample),
                         harmonic_beyond_bound=sum(r["harmonic"]>=r["pole_bound"] for r in sample),
                         quadratic_beyond_estimate=sum(r["quadratic"]>=r["pole_estimate"] for r in sample),
                         harmonic_beyond_estimate=sum(r["harmonic"]>=r["pole_estimate"] for r in sample),
                         median_pole_bound_ratio=float(np.median([r["pole_bound"]/r["pole_estimate"] for r in sample])),
                         width_min=float(widths.min()),width_median=float(np.median(widths)),width_max=float(widths.max()),
                         widths_below_01=int(np.sum(widths<.01)),widths_below_05=int(np.sum(widths<.05)),widths_below_10=int(np.sum(widths<.10)),
                         archive_bracket_misses=sum(not(r["lower"]<=r["gap5"]<=r["upper"]) for r in sample),
                         maximum_pole_residual=max(r["pole_residual"] for r in sample))
    return dict(cohorts=out,worst_quadratic=sorted(rows,key=lambda r:r["quadratic"]/r["gap5"],reverse=True)[:10],
                withheld=[r for r in rows if not r["admitted"]])


def read_csv():
    integer={"history","root","pole_p","pole_q","lower_count","upper_count"}
    text={"cohort","arm","upper_method","torsion_sha256"}
    rows=[]
    with (HERE/"brackets.csv").open() as f:
        for record in csv.DictReader(f):
            row={}
            for key,value in record.items():
                if key in text:
                    row[key]=value
                elif key in integer:
                    row[key]=int(value) if value else None
                elif key=="admitted":
                    row[key]=value=="True"
                else:
                    row[key]=float(value)
            rows.append(row)
    assert len(rows)==832
    return rows


def main():
    if len(sys.argv)>1 and sys.argv[1]=="--summary-only":
        rows=read_csv()
    else:
        rows=run_cases()
        with (HERE/"brackets.csv").open("w") as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
            writer.writeheader();writer.writerows(rows)
    (HERE/"summary.json").write_text(json.dumps(summary(rows),indent=2,sort_keys=True,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
