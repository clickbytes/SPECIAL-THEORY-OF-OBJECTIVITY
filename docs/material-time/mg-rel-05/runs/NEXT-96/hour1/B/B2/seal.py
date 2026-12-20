"""Recompute forecasts with the (B,S) equations and lock conditional precision."""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.stats import t
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evidence import B, TRANS, digest, write, receipt
from B3.core import MAIN, PILOT

SIZING = [PILOT,0,1]
ORIGINAL = [PILOT,0,2]


def forecasts(pairs):
    raw = np.array([[p['delta']['B'],p['delta']['S']] for p in pairs],float)
    b,s = raw.T.copy()
    targets = []
    for m in range(216,6**7,5):
        s += 11*s/m+10*b
        b += b/m
        if m+5 in (6**6,6**7):
            targets.append(np.stack((b/(m+5),s/(2*(m+5)**2)),axis=1))
    by_root = np.stack(targets,axis=1).reshape(32,2,2,2)
    return np.concatenate((by_root,by_root.mean(axis=1,keepdims=True)),axis=1)


def size(mu,cov):
    # Project onto the two independent root coordinates to preserve exact
    # pooled redundancy. No independent sampling of pooled components.
    rng = np.random.default_rng(SIZING)
    z = rng.multivariate_normal(np.zeros(8),cov[:8,:8],100000)
    z = np.column_stack((z,(z[:,:4]+z[:,4:])/2))
    design = []
    for k in (64,96,128,160,192,224,256,320,384):
        half = t.ppf(1-.025/12,k-1)*np.sqrt(cov.diagonal())
        width = 1.2*(np.abs(z)+half)/np.sqrt(k)
        power = np.mean(np.all(width<.05*np.abs(mu),axis=1))
        design.append(dict(K=k,power=float(power)))
        if power>=.90:
            break
    return design


def main():
    source = B/'B1/law-check.json'
    dep = B/'B1/receipt.json'
    pilot = B/'B3/pilot.json'
    assert json.loads(dep.read_text())['output_sha256']==digest(source)
    pairs = json.loads(source.read_text())['pairs']
    assert [(p['history'],p['root']) for p in pairs]==[(h,r) for h in range(1,33) for r in (0,1)]
    x = forecasts(pairs)
    avg = x.mean(axis=0)
    ref = json.loads((TRANS/'laws.json').read_text())['passive']['REC05']
    for i,g in enumerate((6,7)):
        np.testing.assert_allclose(avg[2,i],ref[str(g)]['predicted'],rtol=1e-11,atol=0.)
    baseline = x.reshape(32,12)
    indices = np.random.default_rng(ORIGINAL).integers(32,size=(20000,32))
    bootstrap = baseline[indices].mean(axis=1)
    original_ci = np.quantile(bootstrap,[.025/12,1-.025/12],axis=0).T
    cov = np.array(json.loads(pilot.read_text())['covariance'])
    design = size(avg.ravel(),cov)
    names = [f'{r}_g{g}_{name}' for r in ('T','D','pooled') for g in (6,7) for name in ('B_over_M','U')]
    targets = {name:dict(expected=float(mu),margin=.05*abs(float(mu)),
                 archived_history_bootstrap=ci.tolist())
               for name,mu,ci in zip(names,avg.ravel(),original_ci)}
    result = dict(protocol='NEXT-96/B2/v1',conditioning='REC05 g3 only, h1 to h32 equally weighted',
                  sign='far minus local',order=names,targets=targets,
                  original_history_variation='20000 paired history resamples of predictions. Bonferroni percentile intervals over 12 cells, distinct from conditional simulation.',
                  original_history_seed=ORIGINAL,
                  history_predictions=[dict(history=i+1,forecasts=row.tolist()) for i,row in enumerate(baseline)],
                  precision='5% of each absolute prediction. Monte Carlo audit only, no claim of geometric equivalence.',
                  power_method='100000 Gaussian trials with pilot conditional covariance, protecting against 20% higher SD. All 12 simultaneous Student intervals contained in the margins when true error is zero. Planning estimate with fixed variances.',
                  power_seed=SIZING,power_grid=design,underpowered=design[-1]['power']<.90,
                  K=design[-1]['K'],pilot='Eight disposable full repeats, omitted from inference.',
                  inference_streams=dict(namespace=hex(MAIN),SeedSequence='[namespace,h,k,s], h=1..32, k=0..K-1, s=0 slots,1 inheritance,2 innovation,3 neighbor. One untreated birth stream per root. Draws paired between roots. Shared slots and untreated births within root across both passive arms.',
                  bootstrap=[MAIN,0,0]),
                  inference='One conditional observation per complete repeat across the fixed 32 histories. Per-cell Student t intervals with Bonferroni two-sided .05/12, raw and Holm two-sided p for prediction error zero. Also 20000 whole-repeat resamples with identical indices for all original histories, roots, arms, generations and metrics. Report Bonferroni percentile sensitivity.',
                  rule='Any missing or mismatched pair or Holm p<=.05 triggers audit. Precision supported only when every simultaneous Student interval lies strictly within its margin and power target was met. Any wholly disjoint interval contradicts precision. Otherwise unresolved. Report zero-error test separately from practical precision. No adaptive extra repeats.',
                  scope='No additional independent g3 histories. No test of a gap, active drift or asymptotic universality.')
    path = B/'B2/targets.json'
    write(path,result)
    receipt('B2',path,'seal.py',[dep,source,pilot,TRANS/'laws.json',
            *[B/'B3'/f for f in ('core.py','tree.cpp','benchmark.py','resources.json')]],
            dict(original_histories=32,paired_roots=64,targets=12,disposable_repeats=8,
                 planned_repeats=result['K'],power_trials=100000,history_resamples=20000),
            'Direct B,S recurrence agrees with published pooled B,Z predictions. Archived replay checked 384 graph counts.',
            result['original_history_variation'],result['scope'],'Q reviews for Q1 and Q2. No inference before Q2.',
            seeds=dict(pilot=hex(PILOT),power=SIZING,original=ORIGINAL,inference_reserved=hex(MAIN)),
            command='cd runs/NEXT-96/hour1/B && python B3/benchmark.py && python B2/seal.py')
    print(design)
    print(avg)


if __name__=='__main__':
    main()
