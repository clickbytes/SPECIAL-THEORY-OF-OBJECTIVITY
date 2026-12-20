"""Finite-population variance of lazy return difference, known archive."""
import json
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from admissibility import HERE, OUTPUT, LAB
sys.path.insert(0,str(LAB/"runs/NEXT-96/hour1/C/replication-clock-audit"))
from graphs import replay
from stats import load_history

N=37326


def adjacency(edges):
    a,b=np.asarray(edges).T
    mat=sparse.csr_matrix((np.ones(len(a)),(a,b)),shape=(N,N))
    return mat+mat.T


def returns(mat,sources):
    p=sparse.diags(1/np.asarray(mat.sum(axis=1)).ravel())@mat
    lazy=(sparse.eye(N)+p)/2
    results=[]
    for begin in range(0,len(sources),32):
        group=sources[begin:begin+32]
        index=np.arange(len(group))
        x=np.zeros((N,len(group)))
        x[group,index]=1
        for _ in range(8):
            x=lazy@x
        results.extend(x[group,index])
    return np.asarray(results)


def inspect(h,root):
    _,history=load_history(h)
    graphs=replay(h,root,history)
    left,right=[set(map(tuple,np.sort(g,axis=1))) for g in graphs]
    edited=sorted({v for e in left^right for v in e})
    common=adjacency(sorted(left&right))
    distance=dijkstra(common,indices=edited,min_only=True,unweighted=True)
    ops=[adjacency(g) for g in graphs]
    assert np.array_equal(ops[0].sum(axis=1),ops[1].sum(axis=1))
    for op in ops:
        assert np.array_equal(distance,dijkstra(op,indices=edited,min_only=True,unweighted=True))
    near=np.flatnonzero(distance<=3)
    far=np.flatnonzero(distance>=4)
    far_checks=far[np.linspace(0,len(far)-1,3,dtype=int)]
    src=np.r_[near,far_checks]
    diff=returns(ops[0],src)-returns(ops[1],src)
    assert np.max(abs(diff[-3:]))<1e-14
    population=np.zeros(N)
    population[near]=diff[:len(near)]
    strata=[]
    for r in range(4):
        ids=np.flatnonzero(distance==r)
        count=len(ids)
        draws=min(count,2)
        variance=float(np.var(population[ids],ddof=1)) if count>1 else 0.
        component=(count/N)**2*(1-draws/count)*variance/draws if draws else 0.
        strata.append(dict(distance=r,population=count,draws=draws,mean=float(population[ids].mean()) if count else None,
                            nonzero=int(np.sum(abs(population[ids])>1e-14)),
                            exact_variance_component=float(component)))
    sample_size=sum(x["draws"] for x in strata)
    # Match the actual draw count, even if a stratum is empty.
    simple=(1-sample_size/N)*float(np.var(population,ddof=1))/sample_size
    strat=sum(x["exact_variance_component"] for x in strata)
    return dict(history=h,root=root,mean=float(population.mean()),near=len(near),far=len(far),sample_size=sample_size,
                stratum=strata,uniform_variance=simple,stratified_variance=strat,
                ratio=strat/simple if simple else None,far_direct_max_error=float(np.max(abs(diff[-3:]))))


if __name__=="__main__":
    rows=[inspect(h,r) for h in (1,33,107) for r in (0,1)]
    (OUTPUT/"stratified.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    for row in rows:
        print(row["history"],row["root"],row["near"],row["ratio"])
