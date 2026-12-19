"""Exact design-rank and nonlinear conformal-calibration controls."""
import json
from itertools import product
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss

T, X = sp.symbols('t x', real=True)
PHI = (sp.Integer(1), 2*T-1, 2*X-1, 6*T*T-6*T+1, (2*T-1)*(2*X-1), 6*X*X-6*X+1)
THIRDS = [(sp.Rational(i,3), sp.Rational(i+1,3)) for i in range(3)]
POSITIONS = [sp.Rational(1,6),sp.Rational(1,2),sp.Rational(5,6)]


def average_cell(t, x):
    a,b=t; c,d=x
    return [sp.integrate(sp.integrate(f,(T,a,b)),(X,c,d))/((b-a)*(d-c)) for f in PHI]


def average_clock(t, x):
    a,b=t
    return [sp.integrate(f.subs(X,x),(T,a,b))/(b-a) for f in PHI]


def design_record(matrix, expected):
    rank = matrix.rank()
    assert rank == expected, (rank,expected,matrix)
    null=matrix.nullspace()
    assert all(matrix*v==sp.zeros(matrix.rows,1) for v in null)
    a=np.array(matrix.tolist(),dtype=float)
    norms=np.linalg.norm(a,axis=0)
    nonzero=norms>0
    sv=np.linalg.svd(a[:,nonzero]/norms[nonzero],compute_uv=False)
    return dict(shape=list(matrix.shape),rank=rank,expected=expected,nullspace=[[str(x) for x in v] for v in null],
                singular_values_column_normalized=sv.tolist(),zero_columns=np.flatnonzero(~nonzero).tolist(),matrix=[[str(v) for v in row] for row in matrix.tolist()])


def design():
    V=sp.Matrix([average_cell(t,x) for t,x in product(THIRDS,repeat=2)])
    P=sp.Matrix([average_clock((0,1),x) for x in POSITIONS])
    C=sp.Matrix([average_clock(t,x) for t,x in product(THIRDS,POSITIONS)])
    G=sp.Matrix([[int(i==j) for j in range(3)] for i in range(3) for _ in POSITIONS])
    zero=sp.zeros(9,6)
    volume=sp.Matrix.hstack(2*V,V,sp.zeros(9,1))
    clock=sp.Matrix.hstack(C,zero,sp.ones(9,1))
    joint=sp.Matrix.vstack(volume,clock)
    gain=sp.Matrix([[0]*12+[1]])
    density=sp.Matrix([[0]*6+[1]+[0]*6])
    interval_joint=sp.Matrix.vstack(sp.Matrix.hstack(2*V,V,sp.zeros(9,3)),sp.Matrix.hstack(C,zero,G))
    return {name:design_record(A,r) for name,A,r in [
        ('volume_unknown_density',sp.Matrix.hstack(2*V,V),6),('volume_calibrated_density',2*V,6),
        ('whole_clock_known_gain',P,3),('segmented_known_gain',C,6),('segmented_unknown_gain',sp.Matrix.hstack(C,sp.ones(9,1)),6),
        ('joint_unknown',joint,12),('joint_gain_anchor',sp.Matrix.vstack(joint,gain),13),('joint_density_anchor',sp.Matrix.vstack(joint,density),13),
        ('joint_interval_gains',interval_joint,12),('joint_interval_anchors',sp.Matrix.vstack(interval_joint,sp.Matrix.hstack(sp.zeros(3,12),sp.eye(3))),15)]}


def phi(t,x):
    t,x=np.broadcast_arrays(t,x)
    return np.stack((np.ones_like(t),2*t-1,2*x-1,6*t*t-6*t+1,(2*t-1)*(2*x-1),6*x*x-6*x+1),axis=-1)


def predictions(theta,eta,g,order):
    pts,w=leggauss(order); w=w/2
    volume=[]; clock=[]
    for t,x in product(THIRDS,repeat=2):
        a,b=map(float,t); c,d=map(float,x)
        tt=(a+b)/2+(b-a)*pts/2; xx=(c+d)/2+(d-c)*pts/2
        values=np.exp(phi(tt[:,None],xx[None,:])@(2*theta+eta))
        volume.append(np.log(w@values@w))
    for t,x in product(THIRDS,POSITIONS):
        a,b=map(float,t); tt=(a+b)/2+(b-a)*pts/2
        clock.append(g+np.log(w@np.exp(phi(tt,float(x))@theta)))
    return np.array(volume),np.array(clock)


def nonlinear():
    theta=np.array([.04,-.03,.02,.01,-.02,.03]); eta=np.array([-.01,.02,-.02,.01,0,-.03]); g=.015
    delta=np.array([.1,0,0,0,0,0]); variation=np.array([0,.05,0,0,0,0])
    records=[]
    for order in (16,32):
        v,c=predictions(theta,eta,g,order)
        vv,cc=predictions(theta+delta,eta-2*delta,g-.1,order)
        v2,c2=predictions(theta+variation,eta-2*variation,g,order)
        rec=dict(order=order,volume=v.tolist(),clock=c.tolist(),scale_volume_max=float(max(abs(v-vv))),
                 scale_clock_max=float(max(abs(c-cc))),nonconstant_volume_max=float(max(abs(v-v2))),
                 nonconstant_clock_max=float(max(abs(c-c2))),gain_anchor_delta=-.1,density_anchor_delta=-.2)
        assert max(rec['scale_volume_max'],rec['scale_clock_max'],rec['nonconstant_volume_max'])<1e-10
        assert rec['nonconstant_clock_max']>1e-3
        records.append(rec)
    f=T**2*(1-T)**2*sp.prod((X-x)**2 for x in POSITIONS)
    assert all(sp.simplify(f.subs(X,x))==0 for x in POSITIONS)
    off=sp.simplify(f.subs({X:sp.Rational(1,3),T:sp.Rational(1,2)}))
    assert off>0
    return dict(rows=records,off_path_perturbation=str(off),max_grid_difference=max(np.max(abs(np.array(records[0][q])-records[1][q])) for q in ('volume','clock')))


if __name__=='__main__':
    print(json.dumps(dict(schema=1,design=design(),nonlinear=nonlinear()),sort_keys=True,separators=(',',':'),allow_nan=False))
