"""Reproduce the published Xe-124 summary, not raw detector data."""
import json
import numpy as np
from scipy.optimize import minimize_scalar, nnls, brentq, minimize
C_MM_PS = 0.299792458
# Table 3, rounded normalized values in the paper's units.
d = np.array([0., 5.3, 10.5, 15.8, np.inf])
y = np.array([80., 53., 44., 38., 38.])
s = np.array([1., 2., 1., 1., 2.])
BETA, SBETA = .278, .001
REF, SREF = 67.5, 1.7

def gamma(b): return 1/np.sqrt(1-b*b)

def prof(logD, mask):
    D = np.exp(logD)
    X = np.stack([np.exp(-d[mask]/D), np.ones(mask.sum())], 1)
    co, rnorm = nnls(X/s[mask,None], y[mask]/s[mask])
    return rnorm**2, co

def fit(mask):
    lbound, ubound = np.log([.03, 1e4])
    result = minimize_scalar(lambda x: prof(x, mask)[0], bounds=(lbound, ubound), method='bounded', options={'xatol':1e-12})
    x = float(result.x); chi, co = prof(x, mask)
    def interval(delta):
        f=lambda t: prof(t,mask)[0]-chi-delta
        return [float(np.exp(brentq(f,lbound,x))) if f(lbound)>0 else None,
                float(np.exp(brentq(f,x,ubound))) if f(ubound)>0 else None]
    D=float(np.exp(x))
    return dict(D_mm=D, chi2=float(chi), nominal_dof=int(mask.sum()-3), coeff_v_u=co.tolist(),
                profile68_mm=interval(1), profile95_mm=interval(3.841459),
                tau_lab_ps=float(D/(C_MM_PS*BETA)), tau_SR_rest_ps=float(D/(C_MM_PS*BETA*gamma(BETA))))

def compare(k, mask):
    def f(z):
        tau, b = REF+SREF*z[0], BETA+SBETA*z[1]
        D=C_MM_PS*b*tau*gamma(b)**k
        return prof(np.log(D),mask)[0]+float(z@z)
    res=minimize(f,np.zeros(2),method='L-BFGS-B',bounds=[(-10,10),(-10,10)],options={'ftol':1e-14})
    tau,b=REF+SREF*res.x[0], BETA+SBETA*res.x[1]
    return dict(k=k, chi2=float(res.fun), reference_tau_ps=float(tau), beta=float(b), D_mm=float(C_MM_PS*b*tau*gamma(b)**k), converged=bool(res.success))

def main():
    m=np.ones(len(d),dtype=bool)
    low=fit(m)
    alternatives=[compare(k,m) for k in (0,1)]
    noinf=fit(np.isfinite(d))
    loo=[]
    for i in range(len(d)):
        keep=m.copy();keep[i]=False
        loo.append(dict(omitted='infinity' if not np.isfinite(d[i]) else float(d[i]), **fit(keep)))
    output=dict(source='arXiv:nucl-ex/0601002, Table 3; Eq16', beta=BETA, beta_sigma=SBETA,
                gamma=float(gamma(BETA)), low_beta=.178,
                gamma_high_over_low=float(gamma(BETA)/gamma(.178)),
                quote_rest_reference_ps=REF, quote_reference_sigma_ps=SREF,
                fit=low, without_infinity=noinf, leave_one_out=loo,
                model_comparison=alternatives,
                delta_chi2_no_dilation_minus_SR=alternatives[0]['chi2']-alternatives[1]['chi2'])
    print(json.dumps(output,indent=2,allow_nan=False))
    assert 4.5 < low['D_mm'] < 6.7 and all(a['converged'] for a in alternatives)
if __name__=='__main__': main()
