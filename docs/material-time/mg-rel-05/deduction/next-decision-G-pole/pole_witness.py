"""Exact rational Rayleigh upper bound on the two known worst interior poles."""
import csv
import json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import eigsh,splu,LinearOperator

from pole import cases,draws_for,Growth,digest,interior_operator,HERE


def witness(h):
    cohort,h,root,ns,edits,index,_=next(r for r in cases() if r[:3]==("A4r2",h,0))
    control=Growth(root);control.grow(draws_for(ns,h),5)
    raw=np.asarray(control.edges,dtype="<i4")
    assert digest(raw.tobytes())==index[root,5,"control"]["edges_sha256"]
    L,d=interior_operator(raw,174)
    solver=splu(L.astype(float))
    sq=np.sqrt(d)
    inv=LinearOperator(L.shape,matvec=lambda v:sq*solver.solve(sq*v),dtype=float)
    values,vectors=eigsh(inv,k=1,which="LA",v0=np.ones(len(d)))
    # Transform from normalized coordinates to raw generalized eigenvector and quantize.
    value=np.rint(vectors[:,0]/sq*2**40)
    assert np.max(abs(value))*np.max(d)<2**61
    w=value.astype("<i8")
    Lw=L@w
    numerator=sum(int(a)*int(b) for a,b in zip(w,Lw))
    denominator=sum(int(di)*int(wi)**2 for di,wi in zip(d,w))
    assert numerator>0 and denominator>0
    target=next(r for r in csv.DictReader((HERE/"brackets.csv").open()) if r["cohort"]=="A4r2"
                and int(r["history"])==h and int(r["root"])==0 and r["arm"]=="far")
    quad=float(target["quadratic"])
    # Python float ratio is exact for comparisons with the integer rational.
    qn,qd=quad.as_integer_ratio()
    assert numerator*qd<denominator*qn
    return dict(history=h,root=0,rayleigh_numerator=numerator,rayleigh_denominator=denominator,
                pole_upper=numerator/denominator,quadratic=quad,estimate=1/float(values[0]),
                witness_sha256=digest(w.tobytes()),control5_sha256=digest(raw.tobytes()))


if __name__=="__main__":
    (HERE/"pole-witness.json").write_text(json.dumps([witness(h) for h in (121,70)],indent=2,sort_keys=True)+"\n")
