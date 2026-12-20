"""Deterministic conditional first moments and expected traversal sizes."""
import csv
import json
from pathlib import Path
import sys
import mpmath as mp
HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path[:0]=[str(B),str(B/'canonical')]
from evidence import digest,write,receipt
from genealogy import inputs

M0=216


def product(a,m,start=M0):
    # Positive gamma ratios, including a=-6 since start>6.
    x=mp.mpf(start)/5
    y=mp.mpf(m)/5
    z=mp.mpf(a)/5
    return mp.gamma(y+z)*mp.gamma(x)/(mp.gamma(x+z)*mp.gamma(y))


def project(states,pairs):
    result={}
    for g in range(3,13):
        m=6**g
        a,p,z=(product(offset,m) for offset in (1,-6,11))
        singleton=(a-p)/7
        uncompressed=2*a-1
        folded=uncompressed-2*singleton
        draws=a-1-singleton
        cells={}
        for i,root in enumerate(('T','D','pooled')):
            selected=[v for v in pairs if i==2 or v['root']==i]
            count=len(selected)
            k=sum(len(states[v['history'],v['root']][1]) for v in selected)
            b=sum(v['delta']['B'] for v in selected)*a/count
            Z=sum(v['delta']['Z'] for v in selected)*z/count
            u=(Z-(2*m+1)*b)/(2*m*m)
            cells[root]=dict(starts=count,sum_bridge_union=k,
                B_over_M=mp.nstr(b/m,25),U=mp.nstr(u,25),
                expected_unfolded_calls_per_start=mp.nstr(k*uncompressed/count,20),
                expected_implemented_calls_per_start=mp.nstr(k*folded/count,20),
                expected_branch_draws_per_start=mp.nstr(k*draws/count,20))
        result[str(g)]=dict(M=m,events=(m-M0)//5,A1=mp.nstr(a,25),A11=mp.nstr(z,25),
                         A_minus6=mp.nstr(p,25),singleton_per_slot=mp.nstr(singleton,20),cells=cells)
    return result


def main():
    source=B/'B1/law-check.json'
    assert digest(source)=='3ba374e99b76d8d2da75a23da2d161327bb52bafde41453a5bfb0868d21e59c2'
    pairs=json.loads(source.read_text())['pairs']
    states=inputs()
    for v in pairs:
        cuts,_,signed=states[v['history'],v['root']]
        assert sum(signed)==v['delta']['B']
        assert sum(sign*(u+1)*(2*M0-u+1) for sign,i,u,inside in cuts)==v['delta']['Z']
    with mp.workdps(60):
        result=project(states,pairs)
        for g in range(3,7):
            for a in (1,-6,11):
                direct=mp.fprod(1+mp.mpf(a)/m for m in range(216,6**g,5))
                assert abs(direct/product(a,6**g)-1)<mp.mpf('1e-53')
    with mp.workdps(90):
        assert result==project(states,pairs)
    sealed=B/'canonical/sizing.json'
    plan=json.loads(sealed.read_text())
    for name,predicted in zip(plan['order'],plan['targets']):
        root,field=name.split('_',1)
        assert abs(float(result['9']['cells'][root][field])/predicted-1)<1e-10
    path=HERE/'forecasts.json'
    write(path,dict(scope='Deterministic g3 through g12 conditional means, no simulation.',
                    formula='A_a = Gamma((M+a)/5) Gamma(m/5) / (Gamma((m+a)/5) Gamma(M/5)), m=216',
                    mpmath_version=mp.__version__,levels=result))
    receipt('complexity',path,'project.py',[source,sealed,B/'canonical/genealogy.py',B/'B1/check.py',
            B/'canonical/PROOF.md',B/'variance/moments.py',B/'canonical/INPUTS.sha256',B/'canonical/PILOT.sha256'],
            dict(archived_starts=64,sizes=10,prospective_cells=18,new_repeats=0),
            '60 and 90 decimal digit evaluations agree at display precision. Direct products g3-g6 and sealed g9 means verified.',
            'Deterministic conditional first moments. No Monte Carlo interval or runtime prediction.',
            'Fixed-size signed passive marginals and expected recursion sizes only.',
            'No new inference authorization.')
    for g in ('9','10','11','12'):
        print(g,result[g]['cells'])


if __name__=='__main__':
    main()
