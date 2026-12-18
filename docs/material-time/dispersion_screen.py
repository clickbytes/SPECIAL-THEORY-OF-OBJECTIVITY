"""Model-conditional mapping, not a new experimental fit."""
import json
import math
import numpy as np


def run():
    lp=1.616255e-35
    bound=6e-8
    rows=[]
    for label,d in [("axis",[1,0,0]),("face",[1,1,0]),("body",[1,1,1])]:
        n=np.array(d)/np.linalg.norm(d)
        F=float(np.sum(n**4))
        for mode,coef in [("hamiltonian",F),("euclidean_transfer",F+1)]:
            max_lp=math.sqrt(12/coef)/bound
            controls=[]
            for q in [.01,.1]:
                v=q*n
                lam=float(np.sum(4*np.sin(v/2)**2))
                radial=float(n@np.sin(v))/math.sqrt(lam)
                if mode=="euclidean_transfer": radial/=math.sqrt(1+lam/4)
                approx=coef*q*q/8
                controls.append(dict(q=q,exact_delay_fraction=1-radial,leading_delay_fraction=approx,relative_error=(1-radial)/approx-1))
            rows.append(dict(direction=label,mode=mode,F=F,upper_a_over_lplanck=max_lp,upper_a_m=max_lp*lp,controls=controls))
    return dict(schema=1,source="10.1103/PhysRevLett.133.071501",quadratic_bound_over_Eplanck=bound,lplanck_m=lp,rows=rows)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
