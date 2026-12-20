"""Independent scalar scoring and input hash checks on the complete record."""
import csv
import hashlib
import json
from pathlib import Path
import math
import statistics
import pytest
from scipy.stats import t

HERE=Path(__file__).resolve().parent
B=HERE.parent
MG=B.parents[3]


@pytest.mark.parametrize('name',['B1','B2','B3'])
def test_sources(name):
    folder=B/name
    receipt=json.loads((folder/'receipt.json').read_text())
    for path,sha in receipt['input_hashes'].items():
        assert hashlib.sha256((MG/path).read_bytes()).hexdigest()==sha
    assert hashlib.sha256((folder/receipt['artifact']).read_bytes()).hexdigest()==receipt['output_sha256']


def test_targets():
    starts=json.loads((B/'B1/law-check.json').read_text())['pairs']
    plan=json.loads((B/'B2/targets.json').read_text())
    for g in (6,7):
        m=6**g
        p1=math.prod(1+1/i for i in range(216,m,5))
        p11=math.prod(1+11/i for i in range(216,m,5))
        for r,root in enumerate(('T','D','pooled')):
            data=[p['delta'] for p in starts if r==2 or p['root']==r]
            b=p1*statistics.mean(v['B'] for v in data)
            z=p11*statistics.mean(v['Z'] for v in data)
            for key,answer in (('B_over_M',b/m),('U',(z-(2*m+1)*b)/(2*m*m))):
                target=plan['targets'][f'{root}_g{g}_{key}']['expected']
                assert math.isclose(answer,target,rel_tol=1e-11)


def test_statistics():
    report=json.loads((HERE/'statistics.json').read_text())
    k=report['K']
    assert k==128
    cells=report['cells']
    values={name:[[] for _ in range(k)] for name in cells}
    seen=set()
    with (HERE/'continuations.csv').open() as stream:
        for row in csv.DictReader(stream):
            i,h,r,g=[int(row[key]) for key in ('repeat','history','root','g')]
            assert (i,h,r,g) not in seen
            seen.add((i,h,r,g))
            for root in ('TD'[r],'pooled'):
                for label,key,denom in [('B_over_M','B',6**g),('U','S',2*6**(2*g))]:
                    x=int(row[key+'_long'])-int(row[key+'_short'])
                    values[f'{root}_g{g}_{label}'][i].append(x/denom)
    assert seen=={(i,h,r,g) for i in range(k) for h in range(1,33) for r in (0,1) for g in (6,7)}
    raw=[]
    for name,blocks in values.items():
        means=list(map(statistics.mean,blocks))
        mu=statistics.mean(means)
        se=statistics.stdev(means)/math.sqrt(k)
        cell=cells[name]
        assert math.isclose(mu,cell['estimate'],rel_tol=1e-12)
        assert math.isclose(se,cell['se'],rel_tol=1e-12)
        p=2*t.cdf(-abs((mu-cell['expected'])/se),k-1)
        raw.append((p,name))
        assert abs(cell['raw_p']-p)<1e-11
        half=t.isf(.025/12,k-1)*se
        assert abs(cell['student_mean_ci'][1]-mu-half)<1e-11
    adjusted=0.
    for j,(p,name) in enumerate(sorted(raw)):
        adjusted=max(adjusted,min(1.,(12-j)*p))
        assert abs(adjusted-cells[name]['holm_p'])<1e-10
