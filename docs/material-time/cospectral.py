"""Non-isomorphic cospectral equal-degree graph counterexample."""
from __future__ import annotations
from itertools import combinations
import json
import numpy as np
from scipy.optimize import brentq


def factors():
    verts=list(__import__("itertools").product(range(4),repeat=2))
    r=np.zeros((16,16),dtype=int)
    s=r.copy()
    steps={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
    for i,(a,b) in enumerate(verts):
        for j,(c,d) in enumerate(verts):
            r[i,j]=int(i!=j and (a==c or b==d))
            s[i,j]=int(((a-c)%4,(b-d)%4) in steps)
    return r,s


def cliques4(a):
    # count each once; only enumerate common-neighbor triples of each minimum vertex
    count=0
    for i in range(len(a)):
        neighbors=[j for j in np.flatnonzero(a[i]) if j>i]
        count+=sum(bool(a[j,k] and a[j,l] and a[k,l]) for j,k,l in combinations(neighbors,3))
    return count


def product(a,n):
    c=np.zeros((n,n),dtype=int)
    for i in range(n):
        c[i,(i+1)%n]=c[(i+1)%n,i]=1
    return np.kron(a,np.eye(n,dtype=int))+np.kron(np.eye(len(a),dtype=int),c)


def saddle(l,b):
    assert abs(l[0])<1e-10 and l[1]>0
    l=l.copy(); l[0]=0.0
    m=brentq(lambda m:float(np.mean(1/(l+m*m)))-b,1e-8,20)
    return dict(m=m,f=.5*(float(np.mean(np.log(l+m*m)))-b*m*m))


def run():
    r,s=factors()
    out=[]
    for a in [r,s]:
        vals=np.linalg.eigvalsh(a)
        out.append(dict(degree=np.sum(a,axis=1).tolist(),exact_srg=bool(np.all(a@a==4*np.eye(16,dtype=int)+2*np.ones((16,16),dtype=int))),
                        adjacency_eigenvalues=vals.tolist(),cliques4=cliques4(a)))
    products=[]
    for n in [5,8,16]:
        A,B=product(r,n),product(s,n)
        l1=np.linalg.eigvalsh(8*np.eye(len(A))-A)
        l2=np.linalg.eigvalsh(8*np.eye(len(B))-B)
        rows=[]
        for b in [.05,.1,.14]:
            x,y=saddle(l1,b),saddle(l2,b)
            rows.append(dict(beta=b,rook=x,shrikhande=y,gap_diff=abs(x["m"]-y["m"]),f_diff=abs(x["f"]-y["f"])))
        products.append(dict(n=n,both_degree8=bool(np.all(A.sum(axis=1)==8) and np.all(B.sum(axis=1)==8)),
                             spectrum_max_diff=float(np.max(abs(l1-l2))),cliques4=[cliques4(A),cliques4(B)],rows=rows))
    return dict(schema=1,factors=out,products=products)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
