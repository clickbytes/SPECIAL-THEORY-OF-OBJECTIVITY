"""Enumerate exact small urn paths and two-repeat sample statistics."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
import moments as v


def branches(m,p,q):
    for plus,minus,frequency in ((1,0,p),(0,1,q),(0,0,m-p-q)):
        if frequency:
            yield p+plus,q+minus,Fraction(frequency,m)


def test_law():
    for m in (1,3,6):
        for p in range(m+1):
            for q in range(m-p+1):
                paths=[]
                for a,b,w in branches(m,p,q):
                    for c,d,z in branches(m+5,a,b):
                        paths.append((a-b,c-d,w*z))
                # For n=2 unbiased variances and covariance reduce to
                # pairwise difference products divided by two.
                means=np.zeros(3)
                square=np.zeros(3)
                for (x,y,w),(u,t,z) in product(paths,repeat=2):
                    sample=np.array([(x-u)**2,(x-u)*(y-t),(y-t)**2])/2
                    means+=float(w*z)*sample
                    square+=float(w*z)*sample**2
                predicted,sampling=v.law(p,q,m+5,m+10,m,2)
                np.testing.assert_allclose(means,predicted,atol=1e-10)
                np.testing.assert_allclose(square-means**2,sampling,atol=1e-9)


def test_shared_and_disjoint():
    a=np.array([1,-1]+[0]*214)
    zero=np.zeros_like(a)
    assert (v.overlaps(a,zero)==0).all()
    full=v.law(1,1)[0]
    np.testing.assert_allclose(v.overlaps(a,a)[:,1],full)
    np.testing.assert_allclose(v.overlaps(a,-a)[:,0],-full)
