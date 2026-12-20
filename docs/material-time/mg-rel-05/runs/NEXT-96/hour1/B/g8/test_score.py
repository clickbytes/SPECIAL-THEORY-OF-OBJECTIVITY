"""Scalar independent recheck of released complete g8 evidence. No simulation."""
from pathlib import Path
import csv
import hashlib
import json
import math
import statistics
from scipy.stats import t

HERE=Path(__file__).resolve().parent
M=1679616


def test_seal():
    for line in (HERE/'INPUTS.sha256').read_text().splitlines():
        sha,path=line.split('  ',1)
        assert hashlib.sha256((HERE/path).read_bytes()).hexdigest()==sha
    report=json.loads((HERE/'receipt.json').read_text())
    assert report['output_sha256']==hashlib.sha256((HERE/'continuations.csv').read_bytes()).hexdigest()


def test_scalar_intervals():
    results=json.loads((HERE/'statistics.json').read_text())
    seen=set()
    totals={key:[0]*80 for key in results['cells']}
    slots={}
    with (HERE/'continuations.csv').open() as stream:
        for record in csv.DictReader(stream):
            k,h,r=[int(record[key]) for key in ('repeat','history','root')]
            assert (k,h,r) not in seen
            seen.add((k,h,r))
            assert slots.setdefault((k,h),record['slots_sha256'])==record['slots_sha256']
            for root in ('TD'[r],'pooled'):
                for col,label in (('B','B_over_M'),('S','U')):
                    totals[root+'_'+label][k]+=int(record[col+'_long'])-int(record[col+'_short'])
    assert seen=={(k,h,r) for k in range(80) for h in range(1,33) for r in (0,1)}
    ps=[]
    for name,row in results['cells'].items():
        denom=(64 if name.startswith('pooled') else 32)*(M if name.endswith('_M') else 2*M*M)
        mu=statistics.mean(totals[name])/denom
        se=statistics.stdev(totals[name])/(denom*math.sqrt(80))
        assert math.isclose(mu,row['estimate'],rel_tol=1e-12)
        assert math.isclose(se,row['se'],rel_tol=1e-12)
        half=se*t.ppf(1-.025/6,79)
        assert abs(mu-half-row['student_mean_ci'][0])<1e-12
        assert abs(mu+half-row['student_mean_ci'][1])<1e-12
        p=2*t.cdf(-abs(mu-row['prediction'])/se,79)
        assert abs(p-row['raw_p'])<1e-10
        ps.append((p,row['holm_p']))
    high=0.
    for i,(p,adj) in enumerate(sorted(ps)):
        high=max(high,min(1.,(6-i)*p))
        assert abs(high-adj)<1e-10
