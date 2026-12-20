"""Independent direct-index check of the linear transform and binomial probabilities."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import binom
import sensitivity as s

root = Path(__file__).resolve().parent
result = json.loads((root/'sensitivity.json').read_text())
assert len(result['scenarios']) == len(s.SIZES)*len(s.SCENARIOS)*len(s.PROBABILITIES)*2
pilot = json.loads((root.parent/'next-decision-Q-e1'/'pilot.json').read_text())
matrix, _, _ = s.ep.pilot_matrix(pilot)
support = (matrix-matrix.mean(axis=0))*np.sqrt(8/7)
rng = np.random.default_rng(2026122071)
for n in (32,99,512):
    samples = support[rng.integers(8,size=(n,))]
    indices = rng.integers(n,size=(10000,n))
    estimates = samples.mean(axis=0)[None,:]
    bootstrap = samples[indices].mean(axis=1)[:,None,:]
    lower, upper, valid = s.ep.simultaneous_intervals(estimates,bootstrap)
    for effect,gap,infl in s.SCENARIOS:
        shift = np.array([effect,effect,gap,gap])
        actual = samples*infl+shift
        p = actual.mean(axis=0)[None,:]
        lo,hi,v = s.ep.simultaneous_intervals(p,actual[indices].mean(axis=1)[:,None,:])
        np.testing.assert_allclose(p,estimates*infl+shift,atol=1e-14)
        np.testing.assert_allclose(lo,lower*infl+shift,atol=1e-12)
        np.testing.assert_allclose(hi,upper*infl+shift,atol=1e-12)
        assert np.array_equal(v,valid)
for row in result['scenarios']:
    n,k,p = row['n'],row['minimum_successes'],row['g1_p']
    assert binom.sf(k-1,n,2/3)<s.ep.ALPHA<=binom.sf(k-2,n,2/3)
    for arm,power in row['g1_power'].items():
        rate = p if row['g1_profile']=='all' or arm=='shuffle:r0' else .90
        assert abs(binom.pmf(np.arange(k,n+1),n,rate).sum()-power)<1e-12
print('36 direct-index shift/scale comparisons and 1008 scenario bound checks passed.')
