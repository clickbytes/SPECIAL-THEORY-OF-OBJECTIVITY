"""Exploratory collider acceptance pilot; see collider-protocol.md."""
import json
import numpy as np
from scipy.optimize import brentq

SEED, REP, N = 2026121703, 200, 100000
rng = np.random.default_rng(SEED)

def mean_truncated(scale, a, b):
    # E[T|a<T<b] = a + scale - width/(exp(width/scale)-1)
    w = b-a
    x = w/scale
    term = 0 if x > 700 else w/np.expm1(x)
    return a+scale-term

def measure(u, scale):
    x = rng.exponential(scale, N)
    a, b = 1/u, 8/u
    y = x[(x>=a)&(x<=b)]
    sample = y.mean()
    try:
        fit = brentq(lambda s:mean_truncated(s,a,b)-sample, .001, 1000)
    except ValueError:
        fit = np.nan
    return sample, fit, len(y)

def summarize(z, truth):
    z = np.asarray(z)
    v = z[np.isfinite(z)]
    sd = v.std(ddof=1)
    return dict(mean=float(v.mean()), bias=float(v.mean()-truth), sd=float(sd),
                mcse=float(sd/np.sqrt(len(v))), convergence=float(len(v)/len(z)))

def main():
    report = {"seed":SEED,"replicates":REP,"generated_per_setting":N,"cases":[]}
    for high in (1,1.05):
        lo, hi = np.array([measure(2,1) for _ in range(REP)]), np.array([measure(10,high) for _ in range(REP)])
        truth = high-1
        naive = summarize(hi[:,0]/lo[:,0]-1,truth)
        correct = summarize(hi[:,1]/lo[:,1]-1,truth)
        passed = abs(correct["bias"]) <= 2*correct["mcse"]+.003 and correct["convergence"]>=.99
        report["cases"].append({"truth":truth,"mean_accepted_low":float(lo[:,2].mean()),"mean_accepted_high":float(hi[:,2].mean()),"naive":naive,"corrected":correct,"passed":bool(passed)})
    print(json.dumps(report,indent=2))
    assert all(c["passed"] for c in report["cases"])

if __name__=="__main__":
    main()
