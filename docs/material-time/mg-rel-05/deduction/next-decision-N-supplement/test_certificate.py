"""Exact and directed arithmetic checks specific to N03."""
from fractions import Fraction as F

import numpy as np
from scipy import sparse
import pytest

from certificate import (upper_fraction,comparison_solve,exact_matrix,residual_action,
                         dyadic_scales,exact_controls,CertificationHold,certify)


def test_upward_rounding_and_holds():
    for value in (F(0),F(1,3),F(1)+F(1,2**54),F(1234567,2**100)):
        rounded=upper_fraction(value)
        assert F(rounded)>=value
    for value in (F(-1),F(1,2**1075),F(10**400)):
        with pytest.raises(CertificationHold):
            upper_fraction(value)


def test_comparison_inverse_exact_small():
    lower=sparse.csr_matrix(np.array([[1.,0.,0.],[-.5,1.,0.],[.25,-.125,1.]]))
    csc=lower.tocsc()
    rhs=np.array([1.,2.,3.])
    forward=comparison_solve(lower,[F(x) for x in lower.data],rhs)
    backward=comparison_solve(csc,[F(x) for x in csc.data],rhs,transpose=True)
    assert list(map(F,forward))==[F(1),F(5,2),F(57,16)]
    assert list(map(F,backward))==[F(47,16),F(19,8),F(3)]


def test_exact_residual_permutation_and_weight():
    lap,degree=exact_matrix(3,np.array([[0,1],[1,2]]))
    lower=sparse.csr_matrix(np.array([[1.,0.,0.],[-.5,1.,0.],[.25,-.125,1.]]))
    csc=lower.tocsc()
    d=np.array([2.,-3.,.5])
    z=np.array([1.,2.,3.])
    perm=np.array([2,0,1])
    inverse=np.argsort(perm)
    tf=F(.1)
    dense=lap.toarray()
    lf=[[F(float(x)) for x in row] for row in lower.toarray()]
    truth=[]
    for i in range(3):
        row=[]
        for j in range(3):
            orig_i,orig_j=inverse[i],inverse[j]
            a=F(int(dense[orig_i,orig_j]))-(tf*int(degree[orig_i]) if i==j else 0)
            a-=sum(lf[i][k]*F(float(d[k]))*lf[j][k] for k in range(3))
            row.append(a)
        truth.append(row)
    expected=[sum(abs(x)*F(float(w)) for x,w in zip(row,z)) for row in truth]
    weighted,norm,nnz=residual_action(lap,degree,.1,perm,lower,csc,
                                     [F(x) for x in lower.data],[F(x) for x in csc.data],d,z)
    assert all(F(float(a))>=b for a,b in zip(weighted,expected))
    assert norm==max(sum(abs(x) for x in row) for row in truth)
    assert nnz==sum(x!=0 for row in truth for x in row)


def test_dyadic_scale_exact():
    d=np.array([-2.,.75,1e-12,1e12])
    scales=dyadic_scales(d)
    assert all(F(float(r))**2*abs(F(float(p)))>=1 for r,p in zip(scales,d))
    with pytest.raises(CertificationHold):
        dyadic_scales(np.array([0.]))


def test_exact_count_battery():
    rows=exact_controls()
    assert len(rows)==50
    assert not any(row["wrong"] for row in rows)
    assert any(row["status"]=="CERTIFIED" for row in rows)
    assert all(row["status"]!="CERTIFIED" for row in rows if row["exact_nullity"])
