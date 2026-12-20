"""Recompute all signed contrasts by direct terminal offsets on existing seeds."""
import csv
import json
import math
from pathlib import Path
import statistics
import time
from scipy.stats import t
from genealogy import M, inputs, write, digest, HERE
from validate9 import explicit


def main():
    receipt=json.loads((HERE/'receipt.json').read_text())
    source=HERE/'continuations.csv'
    assert digest(source)==receipt['output_sha256']
    stats=json.loads((HERE/'statistics.json').read_text())['cells']
    states=inputs()
    totals={name:[0]*96 for name in stats}
    seen=set()
    with source.open() as stream:
        for record in csv.DictReader(stream):
            k,h,r,b,s=[int(v) for v in record.values()]
            assert (k,h,r) not in seen
            seen.add((k,h,r))
            assert explicit(states[h,r],h,k,r)==(b,s)
            for name in ('TD'[r],'pooled'):
                totals[name+'_B_over_M'][k]+=b
                totals[name+'_U'][k]+=s
    assert seen=={(k,h,r) for k in range(96) for h in range(1,33) for r in range(2)}
    raw=[]
    for name,row in stats.items():
        denom=(64 if name.startswith('pooled') else 32)*(M if name.endswith('_M') else 2*M*M)
        mu=statistics.mean(totals[name])/denom
        se=statistics.stdev(totals[name])/(denom*math.sqrt(96))
        assert math.isclose(mu,row['estimate'],rel_tol=1e-12)
        assert math.isclose(se,row['se'],rel_tol=1e-12)
        half=se*t.ppf(1-.025/6,95)
        assert abs(mu-half-row['student_mean_ci'][0])<1e-12
        assert abs(mu+half-row['student_mean_ci'][1])<1e-12
        p=2*t.cdf(-abs(mu-row['prediction'])/se,95)
        assert abs(p-row['raw_p'])<1e-10
        raw.append((p,row['holm_p']))
    high=0.
    for i,(p,adj) in enumerate(sorted(raw)):
        high=max(high,min(1.,(6-i)*p))
        assert abs(high-adj)<1e-10
    write(HERE/'audit.json',dict(archive=digest(source),script=digest(Path(__file__)),
          same_seeds=True,rows=len(seen),explicit_offset_matches=len(seen),scalar_score_matches=len(stats),
          limitations='Independent iterative offset summation and scalar score recomputation. Same archived g3 cuts, Dirichlet generator and exact input streams.'))
    print('All rows, intervals and Holm scores verified.')


if __name__=='__main__':
    main()
