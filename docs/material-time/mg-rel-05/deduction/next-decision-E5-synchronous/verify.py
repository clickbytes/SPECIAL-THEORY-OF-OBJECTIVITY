"""Exact small motif resistance and synchronous word controls for A/B."""
import json
from fractions import Fraction
from pathlib import Path
import math
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import eigsh,spsolve

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
RULES=("A","B")
WORDS=("TTTT","DDDD","TDTD")


def laplacian(edges,n):
    u,v=np.asarray(edges).T
    A=sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    d=np.asarray(A.sum(axis=1)).ravel()
    assert A.nnz==2*len(edges) and d.min()>0
    return A,sparse.diags(d)-A,d


def rational_solve(matrix,rhs):
    rows=[[Fraction(int(x)) for x in row]+[Fraction(int(y))] for row,y in zip(matrix,rhs)]
    n=len(rows)
    for i in range(n):
        pivot=next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[pivot]=rows[pivot],rows[i]
        p=rows[i][i];rows[i]=[x/p for x in rows[i]]
        for j in range(n):
            if j==i:continue
            ratio=rows[j][i]
            rows[j]=[a-ratio*b for a,b in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]


def motif(edges):
    A,L,d=laplacian(edges,6)
    assert d[0]==d[1]==1 and sorted(d[2:])==[2,2,3,3]
    keep=[0,2,3,4,5]
    inject=[1,0,0,0,0]
    potential=rational_solve(L.toarray()[np.ix_(keep,keep)],inject)
    R=potential[0]
    distance=int(shortest_path(A,directed=False,indices=0,unweighted=True)[1])
    assert R>=2 and distance>=2
    return R,distance


def expand(edges,n,patch):
    result=[]
    for a,b in edges:
        ids=[a,b,*range(n,n+4)];n+=4
        result.extend((ids[u],ids[v]) for u,v in patch)
    return result,n


def observed(edges,n):
    A,L,d=laplacian(edges,n)
    distance=int(shortest_path(A,directed=False,indices=0,unweighted=True)[1])
    diameter=max(float(shortest_path(A,directed=False,indices=np.arange(j,min(j+32,n)),unweighted=True).max())
                 for j in range(0,n,32))
    keep=np.arange(n)!=1
    injection=np.zeros(n);injection[0]=1;injection[1]=-1
    R=float(spsolve(L[keep][:,keep].tocsc(),injection[keep])[0])
    D=sparse.diags(1/np.sqrt(d));normalized=(D@L@D).tocsr()
    if n<=256:
        vals=eigh(normalized.toarray(),eigvals_only=True,subset_by_index=[0,2])
    else:
        vals,vec=eigsh(normalized,k=3,sigma=-1e-6,which="LM",tol=1e-12,
                       v0=np.sin(np.arange(n)+.1))
        assert np.max(np.linalg.norm(normalized@vec-vec*vals,axis=0))<1e-9
        vals=np.sort(vals)
    assert abs(vals[0])<1e-10 and vals[1]>0
    degrees=np.bincount(d.astype(int)).tolist()
    return dict(distance=distance,diameter=int(diameter),resistance=R,gap=float(vals[1]),degree_histogram=degrees)


def main():
    source=json.loads((LAB/"models.json").read_text())["grammars"]
    motifs={}
    for rule in RULES:
        motifs[rule]={}
        for tag in ("T","D"):
            R,L=motif(source[rule][tag])
            motifs[rule][tag]=dict(resistance=str(R),distance=L,
                                  gap_inverse_M_exponent=1+math.log(float(R))/math.log(6),
                                  diameter_M_exponent=math.log(L)/math.log(6))
    rows=[]
    for rule in RULES:
        for word in WORDS:
            edges=[(0,1)];n=2;R=Fraction(1);L=1
            for g,tag in enumerate(word,1):
                edges,n=expand(edges,n,source[rule][tag])
                R*=Fraction(motifs[rule][tag]["resistance"]);L*=motifs[rule][tag]["distance"]
                obs=observed(edges,n);M=len(edges)
                assert M==6**g and n==2+4*(M-1)//5
                assert obs["distance"]==L and abs(obs["resistance"]/float(R)-1)<1e-10
                assert L<=obs["diameter"]<=10*L
                if g>=2:assert 1/(72*M*float(R))<=obs["gap"]<=144/(M*float(R))
                rows.append(dict(rule=rule,word=word[:g],g=g,n=n,M=M,expected_R=str(R),expected_L=L,**obs))
    for word in sorted({r["word"] for r in rows}):
        A=[r["degree_histogram"] for r in rows if r["rule"]=="A" and r["word"]==word]
        B=[r["degree_histogram"] for r in rows if r["rule"]=="B" and r["word"]==word]
        assert A==B
    pure_gap_diff=math.log(12/11)/math.log(6)
    pure_diam_diff=math.log(4/3)/math.log(6)
    out=dict(motifs=motifs,checks=rows,gap_inverse_exponent_difference_per_D_fraction=pure_gap_diff,
             diameter_exponent_difference_per_D_fraction=pure_diam_diff)
    (HERE/"results.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    print(motifs,pure_gap_diff,pure_diam_diff)


if __name__=="__main__":
    main()
