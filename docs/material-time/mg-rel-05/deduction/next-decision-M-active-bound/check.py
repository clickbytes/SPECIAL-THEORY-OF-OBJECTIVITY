"""Enumerate endpoint-coordinate and neighbor-support bounds with exact rationals."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path[:0]=[str(HERE.parent/'next-decision-M-active'),str(LAB)]
import active
from recovery01 import experiment as native

FIXTURES=(active.LONG, active.SHORT[:1]+((1,3),)+active.SHORT[2:5]+((5,2),)+active.SHORT[6:])

def defect(left,right):
    e,t=left
    g,u=right
    E=sum(int(a!=b)+int(c!=d) for (a,c),(b,d) in zip(e,g))
    T=sum(a!=b for a,b in zip(t,u))
    return E,T

def neighbor_values(arm):
    edges,tags=arm
    out=[]
    for i,edge in enumerate(edges):
        adjacent=[j for j,e in enumerate(edges) if i!=j and set(edge).intersection(e)]
        assert adjacent and len(adjacent)<=4
        out.append(F(sum(tags[j] for j in adjacent),len(adjacent)))
    return out

def bounds(left,right,start_E,K,stats):
    M=len(left[0])
    E,T=defect(left,right)
    assert E<=start_E+5*K and T<=6*K
    nleft=neighbor_values(left)
    nright=neighbor_values(right)
    affected=sum(a!=b for a,b in zip(nleft,nright))
    assert affected<=5*E+4*T
    dx=F(sum(right[1])-sum(left[1]),M)
    dn=sum((b-a for a,b in zip(nleft,nright)),F(0))/M
    delta=dn-dx
    assert abs(dx)<=F(T,M)
    assert abs(delta)<=F(5*(E+T),M)<=F(5*start_E+55*K,M)
    stats['states']+=1
    stats['max_affected']=max(stats['max_affected'],affected)
    stats['max_abs_delta']=max(stats['max_abs_delta'],abs(delta))
    if E or T:
        stats['max_support_fraction']=max(stats['max_support_fraction'],F(affected,5*E+4*T))
        stats['max_delta_fraction']=max(stats['max_delta_fraction'],abs(delta)/F(5*(E+T),M))

def event(left,right,i,a,b,initial,K,stats):
    E,T=defect(left,right)
    vdiff=left[0][i][1]!=right[0][i][1]
    tdiff=left[1][i]!=right[1][i]
    l=active.sub(*left,i,a)
    r=active.sub(*right,i,b)
    e,t=defect(l,r)
    assert e==E+(5-int(vdiff))*int(a!=b)
    assert t==T-int(tdiff)+6*int(a!=b)
    bounds(l,r,initial,K+int(a!=b),stats)
    return l,r

def main():
    # Match the real native patch arrays, including their child ordering and orientation.
    for T in (0,1):
        parent=((0,1),)
        actual,_=native.m.mg4.run.insert((0,1),native.m.TD.patch(1-T),2)
        assert tuple(map(tuple,actual))==active.sub(parent,(T,),0,T)[0]
    stats=dict(states=0,max_affected=0,max_abs_delta=F(0),max_support_fraction=F(0),max_delta_fraction=F(0))
    one=two=0
    selected=[(1,)*7,(0,)*7,(0,)*6+(1,),(1,)+(0,)*6,(1,0,1,0,1,0,1)]
    for long in FIXTURES:
        for tags in itertools.product((0,1),repeat=7):
            l,r=(active.SHORT,tags),(long,tags)
            init=defect(l,r)[0]
            for i in range(7):
                for a,b in itertools.product((0,1),repeat=2):
                    event(l,r,i,a,b,init,0,stats)
                    one+=1
        for tags in selected:
            l,r=(active.SHORT,tags),(long,tags)
            init=defect(l,r)[0]
            for i,j in itertools.product(range(7),range(12)):
                for a,b,c,d in itertools.product((0,1),repeat=4):
                    l1,r1=active.sub(*l,i,a),active.sub(*r,i,b)
                    event(l1,r1,j,c,d,init,int(a!=b),stats)
                    two+=1
    print(json.dumps(dict(one_step=one,two_step=two,**stats),indent=2,default=str))

if __name__=='__main__':
    main()
