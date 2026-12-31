"""MG III R03J spatial Markov chain. Unit masses, dimensionless links."""
import itertools as it
import json
import numpy as np
import sympy as s
from mixed import R,triads

I=s.eye(3)
X=s.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
Y=s.Matrix([[0,0,1],[0,1,0],[-1,0,0]])
Z=s.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
moves=[I,X,Y,Z]
laws=['quarters','skew','subgroup','hold']
weights=[[25]*4,[50,44,5,1],[50,50,0,0],[50,44,5,1]]
lengths=[16,64,256,1024,4096,16384,65536]
M=1024


def model(index):
    group=[I]
    for g in group:
        for h,w in zip(moves,weights[index]):
            if w and g*h not in group:
                group.append(g*h)
    n=len(group)
    assert n==(4 if index==2 else 24)
    assert all(g.det()==1 and g.T*g==I for g in group)
    seq=[[group.index(g*h) if w else 0 for h,w in zip(moves,weights[index])] for g in group]
    p=s.zeros(n)
    for i,row in enumerate(seq):
        for j,w in zip(row,weights[index]):
            p[i,j]+=s.Rational(w,100)
    assert p*s.ones(n,1)==s.ones(n,1) and p.T*s.ones(n,1)==s.ones(n,1)
    if index==3:
        p[0,:]=p[0,:]/4
        p[0,0]+=s.Rational(3,4)
    pi=s.ones(n,1)
    if index==3:
        pi[0]=4
    pi=pi/sum(pi)
    assert p.T*pi==pi
    b=R[3]
    mats=[g*b*g.T for g in group]
    mean=sum((t*x for t,x in zip(pi,mats)),s.zeros(3))
    if index<2:
        assert mean==s.Rational(43,100)*I
        alt=triads([1,2,6])[3]
        assert sum((g*alt*g.T for g in group),s.zeros(3))/n==3*I
    if index==3:
        assert mean==(s.Rational(43,100)*24*I+3*b)/27
    if index>=2:
        assert mean!=s.trace(mean)/3*I
    return (np.array(seq),np.array(p,float),np.array(pi,float).ravel(),
            np.array([np.array(t,float) for t in mats]),mean)


def mse(p,pi,delta,n):
    # Stationary two-point sum via the geometric series on centered states.
    a=p-pi[None,:]
    e=np.eye(len(p))
    t=np.linalg.inv(e-a)
    q=a@((n-1)*e-n*a+np.linalg.matrix_power(a,n))@t@t
    h=delta.reshape(len(p),9)
    return float(np.sum(pi[:,None]*((n*e+2*q)@h)*h)/n**2)


def brute(p,pi,delta,n):
    def visit(i,k,v,prob):
        if k==1:
            return prob*np.sum(v*v)/n**2
        return sum(visit(j,k-1,v+delta[j],prob*p[i,j]) for j in np.flatnonzero(p[i]))
    return sum(visit(i,n,delta[i],pi[i]) for i in range(len(pi)))


def spread(b):
    v=np.linalg.eigvalsh(b)**(-.5)
    return np.ptp(v,axis=-1)/np.mean(v,axis=-1)


def stats(x):
    return [float(np.mean(x)),float(np.std(x,ddof=1)/np.sqrt(len(x))),
            *np.quantile(x,[.05,.50,.95]).tolist()]


def execute(index,start):
    seq,p,pi,mats,exact=model(index)
    expected=np.array(exact,float)
    delta=mats-expected
    for n in range(1,6):
        assert abs(mse(p,pi,delta,n)-brute(p,pi,delta,n))<1e-12
    rng=np.random.Generator(np.random.PCG64([20261231,41,index,start]))
    ids=rng.choice(len(pi),size=M,p=pi) if start else np.zeros(M,dtype=int)
    cum=np.zeros((M,3,3))
    report=dict(law=laws[index],stationary=bool(start),states=len(pi),
                limit=list(map(str,exact)),spread=float(spread(expected)),rows=[])
    # With a common draw at each link, a row of this table has exactly
    # 400 equally likely entries. For the hold law only state zero slows.
    table=np.repeat(seq,4*np.array(weights[index]),axis=1)
    if index==3:
        table[0,:100]=np.repeat(seq[0],weights[index])
        table[0,100:]=0
    assert all(np.allclose(np.bincount(v,minlength=len(pi))/400,p[j]) for j,v in enumerate(table))
    for n in range(1,lengths[-1]+1):
        cum+=mats[ids]
        ids=table[ids,rng.integers(400,size=M)]
        if n in lengths:
            mean=cum/n
            sm=stats(np.sum((mean-expected)**2,axis=(1,2)))
            oracle=mse(p,pi,delta,n)
            row=dict(n=n,squared=sm,spread=stats(spread(mean)))
            if start:
                row.update(oracle=oracle,z=(sm[0]-oracle)/sm[1])
            report['rows'].append(row)
    report['end_ok']=bool(abs(report['spread']-report['rows'][-1]['spread'][0])<.05)
    return report


if __name__=='__main__':
    for i,j in it.product(range(4),range(2)):
        print(json.dumps(execute(i,j),separators=(',',':')),flush=True)
