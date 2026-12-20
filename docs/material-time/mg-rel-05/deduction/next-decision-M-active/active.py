"""Exact active-versus-passive signed bridge recurrences on small graphs."""
from fractions import Fraction as F
from functools import lru_cache
import itertools
import json

SHORT=((0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3))
LONG=SHORT[:2]+((2,3),)+SHORT[3:5]+((5,0),)+SHORT[6:]

@lru_cache(None)
def metrics(edges):
    m=len(edges)
    n=max(max(e) for e in edges)+1
    links=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        links[u].append((i,v))
        links[v].append((i,u))
    b=s=0
    for i,(u,v) in enumerate(edges):
        found={u}
        todo=[u]
        vol=0
        for x in todo:
            vol+=len(links[x])
            for j,y in links[x]:
                if j!=i and y not in found:
                    found.add(y)
                    todo.append(y)
        if v not in found:
            b+=1
            s+=vol*(2*m-vol)
    return b,s,s+(2*m+1)*b

def sub(edges, tags, i, birth):
    u,v=edges[i]
    n=max(max(e) for e in edges)+1
    if birth:
        patch=((u,n),(n,v),(n,n+1),(n+1,n+2),(n+2,n+3),(n+3,n+1))
    else:
        patch=((u,n),(n,n+1),(n+1,n+3),(n,n+2),(n+2,n+3),(n+3,v))
    ed=list(edges)
    ty=list(tags)
    ed[i]=ed[-1]
    ty[i]=ty[-1]
    ed.pop()
    ty.pop()
    return tuple(ed)+patch,tuple(ty)+(birth,)*6

def neighbor_tags(edges,tags,i):
    a=set(edges[i])
    adjacent=[j for j,e in sorted(enumerate(edges),key=lambda q:q[1])
              if i!=j and a.intersection(e)]
    return [tags[j] for j in adjacent] or [tags[i]]

def births(l,r,i):
    e,t=l
    g,u=r
    a,b=t[i],u[i]
    out={(x,y):F(0) for x,y in itertools.product((0,1),repeat=2)}
    out[a,b]+=F(1,2)
    out[1-a,1-b]+=F(1,8)
    ln=neighbor_tags(e,t,i)
    rn=neighbor_tags(g,u,i)
    for j,x in enumerate(ln):
        for k,y in enumerate(rn):
            width=max(F(0),min(F(j+1,len(ln)),F(k+1,len(rn)))-max(F(j,len(ln)),F(k,len(rn))))
            out[x,y]+=F(3,8)*width
    assert sum(out.values())==1
    return {k:v for k,v in out.items() if v}

def diff(left,right):
    return tuple(y-x for x,y in zip(metrics(left[0]),metrics(right[0])))

def marginal(arm):
    edges,tags=arm
    m=len(edges)
    x=F(sum(tags),m)
    neighbor=sum((F(sum(ns),len(ns)) for ns in (neighbor_tags(edges,tags,i) for i in range(m))),F(0))/m
    p=F(3,4)*x+F(1,8)+F(3,8)*(neighbor-x)
    return p,x,neighbor-x

def predicted(delta,m,forcing):
    b,s,z=delta
    return ((1+F(1,m))*b+forcing,(1+F(11,m))*s+10*b+7*(2*m+3)*forcing,
            (1+F(11,m))*z+(16*m+32)*forcing)

def evaluate(left,right,children=False):
    m=len(left[0])
    p,x,d=marginal(left)
    q,y,e=marginal(right)
    forcing=q-p
    assert forcing==F(3,4)*(y-x)+F(3,8)*(e-d)
    result=[F(0)]*3
    pmismatch=F(0)
    birth_sum=F(0)
    branch=[]
    for i in range(m):
        for (a,b),prob in births(left,right,i).items():
            weight=prob/m
            l=sub(*left,i,a)
            r=sub(*right,i,b)
            actual=diff(l,r)
            for k,value in enumerate(actual):
                result[k]+=weight*value
            pmismatch+=weight*(a!=b)
            birth_sum+=weight*(b-a)
            if children:
                branch.append((weight,l,r))
    assert birth_sum==forcing
    assert tuple(result)==predicted(diff(left,right),m,forcing)
    return tuple(result),pmismatch,forcing,branch

def case(tags,depth):
    l,r=(SHORT,tags),(LONG,tags)
    first,mis,forcing,children=evaluate(l,r,depth==2)
    record=dict(tags=tags,mismatch=mis,forcing=forcing,mean=first,
                passive=predicted(diff(l,r),7,F(0)))
    if depth==2:
        second=[F(0)]*3
        f2=mm=F(0)
        for weight,left,right in children:
            value,mis2,force2,_=evaluate(left,right)
            for k,x in enumerate(value):
                second[k]+=weight*x
            f2+=weight*force2
            mm+=weight*mis2
        assert tuple(second)==predicted(first,12,f2)
        record.update(second_mean=second,second_mismatch=mm,second_forcing=f2,
                      second_passive=predicted(record['passive'],12,F(0)),first_branches=len(children))
    return record

def main():
    all_tags=list(itertools.product((0,1),repeat=7))
    records=[case(t,1) for t in all_tags]
    selected=[(1,)*7,(0,)*7,(0,)*6+(1,),(1,)+(0,)*6,(1,0,1,0,1,0,1)]
    deeper=[case(t,2) for t in selected]
    # Source stem contributes exactly (1, 7(2m+3), 16m+32) for T versus D.
    same, unequal=[],[]
    for i in range(7):
        l,r=(SHORT,(0,)*7),(LONG,(0,)*7)
        base=diff(sub(*l,i,0),sub(*r,i,0))
        for a,b in itertools.product((0,1),repeat=2):
            actual=diff(sub(*l,i,a),sub(*r,i,b))
            source=tuple(x-y for x,y in zip(actual,base))
            expected=tuple((b-a)*v for v in (1,7*17,16*7+32))
            assert source==expected
            (same if a==b else unequal).append(dict(slot=i,births=[a,b],difference=actual,source=source))
    out=dict(initial_metrics=[metrics(SHORT),metrics(LONG)],all_tag_assignments=records,
             two_step=deeper,forced_equal=same,forced_unequal=unequal,
             equal_probability_mismatches=sum(x['forcing']==0 and x['mismatch']>0 for x in records),
             unequal_probability=sum(x['forcing']!=0 for x in records))
    print(json.dumps(out,indent=2,default=str))

if __name__=='__main__':
    main()
