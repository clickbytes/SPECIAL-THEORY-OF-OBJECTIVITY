"""Frozen synthetic log-rate experiment; no empirical data."""
import json
import platform
import numpy as np
from scipy.special import ndtr
from scipy import __version__ as scipy_version

SEED = 20261217
N = 100_000
Z = 1.959963984540054
W = np.array([-1, 1, 1, -1])
rng = np.random.Generator(np.random.PCG64(SEED))
base = np.log([10., 20., 8., 16.])
common = np.array([0., 0., 1., 1.])
differential = np.array([0., 0., 1., 0.])
gain = np.array([[1., 0.], [1., 0.], [0., 1.], [0., 1.]])
X = np.column_stack((common, differential, differential))
X_cal = np.vstack((X, [0., 0., 1.]))
assert np.all(W @ gain == 0)
assert W @ common == 0
assert W @ differential == 1
assert np.linalg.matrix_rank(X) == 2
assert np.linalg.matrix_rank(X_cal) == 3

def rejection(mu, sd, threshold):
    return float(ndtr((-threshold-mu)/sd) + ndtr((mu-threshold)/sd))

def run():
    rows = []
    for s in [0.0005, 0.001, 0.0025, 0.005, 0.01]:
        y = base + rng.normal(0, s, (N, 4)) + rng.normal(0, 5*s, (N,2)) @ gain.T
        covariance = (s*s)*np.eye(4)+(5*s)**2*gain@gain.T
        sd = float(np.sqrt(W @ covariance @ W))
        assert np.isclose(sd, 2*s, rtol=1e-14)
        for label, obs, truth in [
            ('null', base*0, 0.),
            ('common', common*.02, 0.),
            ('differential', differential*.01, .01),
            ('drift', differential*.01, 0.)
        ]:
            vals = (y + obs) @ W
            mu = float(obs @ W)
            for estimator, est_sd in [('covariance', sd), ('naive',2*np.sqrt(26)*s)]:
                t = Z*est_sd
                rate = float(np.mean(np.abs(vals)>t))
                coverage = float(np.mean(np.abs(vals-truth)<=t))
                expected = rejection(mu,sd,t)
                expected_coverage = 1-rejection(mu-truth,sd,t)
                rows.append(dict(s=s,case=label,estimator=estimator,
                    mean=float(np.mean(vals)),rejection=rate,coverage=coverage,
                    expected_rejection=expected,expected_coverage=expected_coverage,
                    passed=abs(rate-expected)<=.005 and abs(coverage-expected_coverage)<=.005))
    return dict(seed=SEED,n=N,python=platform.python_version(),numpy=np.__version__,scipy=scipy_version,
        rank=int(np.linalg.matrix_rank(X)),calibrated_rank=int(np.linalg.matrix_rank(X_cal)),
        checks_passed=sum(r['passed'] for r in rows),rows=rows)
if __name__ == '__main__':
    r=run()
    print(json.dumps(r,indent=2))
    assert all(x['passed'] for x in r['rows'])
