"""E1 conditional sensitivity, paired linear transformation of frozen bootstrap draws."""
from pathlib import Path
import itertools
import json
import sys
import time
import numpy as np
from scipy.stats import beta, binom

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'next-decision-Q-empirical-power'))
import empirical_power as ep

SIZES = [32,64,99,128,256,512]
SCENARIOS = list(itertools.product([.105,.12],[0.,.035,.075],[1.,2.]))
PROBABILITIES = [.70,.75,.80,.85,.875,.90,.95]
OUTER = INNER = 10000
SEED = 2026122070


def main():
    report = json.loads((HERE.parent/'next-decision-Q-e1'/'pilot.json').read_text())
    matrix,audit,keys = ep.pilot_matrix(report)
    support = (matrix-matrix.mean(axis=0))*np.sqrt(8/7)
    shifts = [np.array([effect,effect,gap,gap]) for effect,gap,_ in SCENARIOS]
    assert all(np.max(abs(support*inflation+shift))<=1
               for (_,_,inflation),shift in zip(SCENARIOS,shifts))
    output = dict(primary_columns=keys, sample_sd=matrix.std(axis=0,ddof=1).tolist(),
                  cp_intervals={arm:dict(
                      successes=v['eligible_pass'],
                      marginal_lower=float(beta.ppf(.05,v['eligible_pass'],9-v['eligible_pass'])),
                      marginal_upper=float(beta.ppf(.95,v['eligible_pass']+1,8-v['eligible_pass'])) if v['eligible_pass']<8 else 1.,
                      simultaneous_lower=float(beta.ppf(ep.ALPHA,v['eligible_pass'],9-v['eligible_pass'])))
                      for arm,v in audit.items()},
                  scenarios=[], outer=OUTER,inner=INNER,seed=SEED)
    for n in SIZES:
        t = time.monotonic()
        rng = np.random.default_rng([SEED,n,0])
        inner_rng = np.random.default_rng([SEED,n,1])
        counts = rng.multinomial(n,np.full(8,1/8),size=OUTER)
        total = np.zeros(len(SCENARIOS),dtype=int)
        for i in range(0,OUTER,32):
            selected = counts[i:i+32]
            estimate = selected @ support/n
            weights = inner_rng.multinomial(n,selected/n,size=(INNER,len(selected)))
            bootstrap = weights @ support/n
            lower,upper,valid = ep.simultaneous_intervals(estimate,bootstrap)
            for j,((_,_,inflation),shift) in enumerate(zip(SCENARIOS,shifts)):
                passed = ep.conditions(estimate*inflation+shift,lower*inflation+shift,
                                       upper*inflation+shift,valid)[-1]
                total[j] += passed.sum()
        for (effect,gap,inflation),hits in zip(SCENARIOS,total):
            lo,hi = ep.monte_carlo_bounds(int(hits),OUTER,.05/(len(SIZES)*len(SCENARIOS)))
            for p in PROBABILITIES:
                for profile in ('all','shuffle_T_only'):
                    probs = {arm:(p if profile=='all' or arm=='shuffle:r0' else .90) for arm in ep.G1_ARMS}
                    k,marginal=ep.exact_g1(n,probs)
                    output['scenarios'].append(dict(n=n,effect=effect,gap=gap,inflation=inflation,
                        continuous_passes=int(hits),continuous_mc=[lo,hi],g1_profile=profile,g1_p=p,
                        minimum_successes=k,g1_power=marginal,
                        joint_lower=max(0.,lo-sum(1-x for x in marginal.values())),
                        joint_upper=min(hi,*marginal.values())))
        print(n, total.tolist(), round(time.monotonic()-t,2), flush=True)
        target=HERE/'sensitivity.json'
        tmp=target.with_suffix('.tmp')
        tmp.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
        tmp.replace(target)

if __name__=='__main__':
    main()
