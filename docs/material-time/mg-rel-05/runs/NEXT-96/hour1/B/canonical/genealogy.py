"""Within-root passive contrast sampler. The roots have independent genealogies."""
import sys
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path[:0]=[str(B),str(B/'variance')]
from evidence import SNAP,digest,write
from B1.check import deletion
from moments import growth

M=6**9
PILOT=0x444d3950
INFERENCE=0x444d3949
FIRST=np.full(216,.2)
BRANCH=np.array([.2,.2,.8])


def prepare(short,long):
    cuts=[]
    signs=[0]*len(short)
    for sign,edges in ((-1,short),(1,long)):
        for i,(u,v,left) in deletion(edges)[1].items():
            vertices=set(left)
            inside=tuple(k for k,(a,b) in enumerate(edges) if a in vertices and b in vertices)
            assert 2*len(inside)+1==u
            cuts.append((sign,i,u,inside))
            signs[i]+=sign
    return cuts,sorted({i for _,i,_,_ in cuts}),signs


def inputs():
    assert digest(SNAP)=='f21a5146bcc7d5abe7885703dc7fcbfdd66ea3fb7c4a11fbf042dc7ad3b725be'
    with np.load(SNAP) as archive:
        return {(h,r):prepare(*(archive[f'h{h}_r{r}_g3_{arm}_passive_edges'].tolist()
                                for arm in ('local','far')))
                for h in range(1,33) for r in range(2)}


def join(n,left,right,r):
    b1,s1,q1=left
    b2,s2,q2=right
    d=10*(n-r)
    return b1+b2,s1+s2+d*b2,q1+q2+2*d*s2+d*d*b2


def terminal(n,draw):
    if n==0:
        return 1,0,0
    if n==1:
        return 2,10,100
    l,r,_=draw(n-1)
    return join(n,terminal(l,draw),terminal(r,draw),r)


def contrast(state,counts,table,m):
    bdiff=sdiff=0
    for sign,i,base,inside in state[0]:
        u=base+10*sum(counts[k] for k in inside)
        b,s,q=table[i]
        bdiff+=sign*b
        sdiff+=sign*(b*u*(2*m-u)+(2*m-2*u)*s-q)
    return bdiff,sdiff


def sample(state,ns,h,k,r,m=M):
    rng=np.random.default_rng([ns,h,k,r])
    counts=rng.multinomial((m-216)//5,rng.dirichlet(FIRST)).tolist()
    def branch(total):
        return rng.multinomial(total,rng.dirichlet(BRANCH)).tolist()
    table={i:terminal(counts[i],branch) for i in state[1]}
    return contrast(state,counts,table,m)


def normalized(raw):
    a=raw.astype(float)
    a[...,0]/=M
    a[...,1]/=2*M*M
    return np.concatenate((a,a.mean(axis=2,keepdims=True)),axis=2).reshape(len(a),32,6)


def exact_sd(states):
    a,b=growth(1,M),growth(2,M)
    v=[0.,0.]
    for (_,r),(_,_,signs) in states.items():
        v[r]+=(b-a*a)*sum(signs)**2+(b-a)*sum(map(abs,signs))
    return np.sqrt(np.array([*v,sum(v)/4]))/(32*M)
