"""Synthetic positive, passive and null controls for the REC01 rule."""
import numpy as np
from audit import adj, balls, traps, infer, gap


def verdict(x):
    rows = infer(x)
    return [all(rows[k,2] < 0 and rows[k,4] <= .05 for k in (i,i+2)) for i in (0,1)]


def test_gate():
    s = np.arange(1,9)[:,None]/100
    # Active and replay both shrink, with no added feedback.
    assert verdict(s * [0,0,-1,-1])==[False,False]
    # Active repair beats replay and decreases from baseline.
    assert verdict(s * [-1,-1,-2,-2])==[True,True]
    # One claim per alternative outcome.
    assert verdict(s * [-1,1,-1,-1])==[True,False]
    assert verdict(s * [-1,-1,1,-1])==[False,True]
    assert verdict(np.zeros((8,4)))==[False,False]


def test_constant_local_defect():
    sums=[]
    fixed=[]
    for n in (174,1038,6222):
        edges = [(i,i+1) for i in range(n-1)]+[(2,6)]
        changed = edges.copy()
        changed[-1],changed[10] = (2,10),(6,11)
        a,b = [adj(np.array(e),n) for e in (edges,changed)]
        assert np.array_equal(a.getnnz(axis=0),b.getnnz(axis=0))
        v,w = [balls(x,np.arange(n)) for x in (a,b)]
        sums.append(int(np.abs(v-w).sum()))
        fixed.append(int(np.abs(v[:174]-w[:174]).sum()))
    assert sums==fixed and sums[0]>0 and len(set(sums))==1


def test_analytic_paths_and_cycles():
    n=174
    path = [(i,i+1) for i in range(n-1)]
    a,b = [adj(np.array(e),n) for e in (path,path+[(n-1,0)])]
    assert traps(a)==128/n and traps(b)==0
    assert abs(gap(a)-(1-np.cos(np.pi/(n-1))))<1e-12
    assert abs(gap(b)-(1-np.cos(2*np.pi/n)))<1e-12
