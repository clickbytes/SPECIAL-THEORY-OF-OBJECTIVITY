"""Symmetry-protected common quadratic principal tensor for two surviving modes."""
import json
import numpy as np
from math import sqrt,hypot
def run():
    U=np.array([[1/sqrt(2),1/sqrt(6)],[-1/sqrt(2),1/sqrt(6)],[0,-2/sqrt(6)]])
    B=np.kron(U,np.array([[1/sqrt(2)],[1/sqrt(2)]]))
    P=B@B.T
    theta=.43
    R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    rows=[]
    for eps in [0,.01,.1,1]:
        D=np.diag([1+eps,4,1,4,1,4])
        eff=np.linalg.eigvalsh(B.T@D@B)
        invariance=float(max(abs(eff-np.linalg.eigvalsh(R.T@B.T@D@B@R))))
        for mu in [.25,1,4]:
            vals=[]
            for k in [.001,.01,.1,1]:
                H=mu**2*(np.eye(6)-P)+k*k*D
                e=np.linalg.eigvalsh(H)
                analytic=None
                if eps==0:
                    rad=hypot(mu**2/2,1.5*k*k)
                    lower=2.5*k*k-(1.5*k*k)**2/(rad+mu**2/2)
                    upper=2.5*k*k+mu**2/2+rad
                    expected=sorted([lower,lower,upper,upper,mu**2+k*k,mu**2+4*k*k])
                    analytic=float(max(abs(e-np.array(expected))))
                vals.append(dict(k=k,eigenvalues=list(map(float,e)),positive=bool(e[0]>0),slopes=list(map(float,e[:2]/k**2)),
                    max_slope_relerror=float(max(abs(e[:2]/k**2-eff)/eff)),normalized_splitting=float((e[1]-e[0])/np.linalg.norm(H)),
                    analytic_error=analytic))
            rows.append(dict(eps=eps,mu=mu,projected_slopes=list(map(float,eff)),basis_rotation_error=invariance,
                splitting=float(eff[1]-eff[0]),analytic_splitting_error=float(abs(eff[1]-eff[0]-eps/3)),rows=vals))
    return dict(schema=1,rank=int(np.linalg.matrix_rank(P)),projector_error=float(np.linalg.norm(P@P-P)),rows=rows)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
