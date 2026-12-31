"""Keplerian clock-ratio design. Units with c absorbed into velocities and U."""
from sympy import Matrix, Rational as R, eye, zeros, sqrt, simplify
import json

X,Y,Z=[eye(3)[:,i] for i in range(3)]
O=zeros(3,1)
points=[(1,0),(0,1),(-1,0),(0,-1),(R(3,5),R(4,5))]
# The semilatus scale u=sqrt(GM/p)/c, oriented (periapsis,tangent).
ell=(X,Y,R(1,4),R(1,100))
another=(Y,Z,R(1,3),R(1,80))
third=(Z,X,R(1,5),R(1,120))
circ=(X,Y,0,R(1,100))


def orbit(spec,subset=points):
    P,Q,e,u=spec
    assert P.dot(Q)==0 and P.dot(P)==Q.dot(Q)==1
    out=[]
    for co,si in subset:
        v=u*(-si*P+(e+co)*Q)
        U=-u**2*(1+e*co)
        assert v.dot(v)/2+U==-u**2*(1-e**2)/2
        out.append((U,v))
    return out


def design(groups,w=None):
    rows=[]
    for j,g in enumerate(groups):
        for U,v in g:
            if w is None:
                cols=[U,v.dot(v)/2,*v]
            else:
                cols=[U,(v+w).dot(v+w)/2]
            rows.append(list(eye(len(groups))[j,:])+cols)
    return Matrix(rows)


def rank(groups,w=None):
    return design(groups,w).rank()-len(groups)


def known(spec,w):
    P,Q,e,u=spec
    return Matrix([[-u*u*e,u*u*e+u*w.dot(Q)],[0,-u*w.dot(P)]])


def run():
    data={}
    for title,w in [('zero',O),('normal',Z/1000),('radial',X/1000),
                    ('tangent',Y/1000),('oblique',(X+2*Y+3*Z)/1000),
                    ('cancel',-Y/400)]:
        for i,specs in enumerate([[circ],[ell],[ell,another],[ell,another,third]]):
            a=rank([orbit(spec) for spec in specs],w)
            b=Matrix.vstack(*(known(spec,w) for spec in specs)).rank()
            assert a==b
            data[title+str(i)]=a
    assert data['zero1']==data['normal1']==data['tangent1']==1
    assert data['radial1']==2 and data['zero0']==0
    assert data['cancel1']==1 and data['tangent2']==2
    assert rank([orbit(ell,[points[0],points[2]])],X/1000)==1
    # Second orbit with a common normal W and an in-plane tangential W
    # respectively. Neither has a sine term but their cosine ratios differ.
    pair=[orbit(ell),orbit(another)]
    assert rank([pair[0]],Z/1000)==rank([pair[1]],Z/1000)==1
    assert rank(pair,Z/1000)==2
    groups=[orbit(s) for s in [ell,another,third]]
    data['unknown_ranks']=[rank(groups[:i]) for i in (1,2,3)]
    assert data['unknown_ranks']==[2,4,4]
    # Two distinct physical parameter choices. Restore each trajectory zero.
    def readings(b,d,w):
        out=[]
        for group in groups:
            a=[b*U+d*(v+w).dot(v+w)/2 for U,v in group]
            out.extend(x-a[0] for x in a)
        return out
    w=(X+2*Y-Z)/2000
    assert readings(3,1,w)==readings(4,2,w/2)
    U,v=groups[0][0]
    extra=(U,v+Y/10000)
    assert rank([*groups,[extra]])==4
    changed=[groups[0]+[extra],*groups[1:]]
    assert rank(changed)==5
    assert rank([groups[0]+[extra]],O)==2
    data['unknown_extra_free']=4
    data['unknown_extra_calibrated']=5
    # Normalize both centered harmonic columns. For nonzero cosine coefficient
    # with quadrature/cosine ratio r the condition number is (sqrt(1+r²)+1)/|r|.
    data['condition']={}
    for r in [R(1,1000),R(1,10),R(1),R(10)]:
        rho=1/sqrt(1+r*r)
        cond=(sqrt(1+r*r)+1)/r
        assert simplify(cond**2-(1+rho)/(1-rho))==0
        data['condition'][str(r)]=float(cond)
    print(json.dumps(data,indent=2))


if __name__=='__main__':
    run()
