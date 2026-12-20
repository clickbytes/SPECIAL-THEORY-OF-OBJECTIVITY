"""Cross-check archived shares, full decomposition and one-step expectation."""
import csv
import hashlib
import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def test_replay():
    with (HERE/'result.json').open() as source:
        blocks = json.load(source)['blocks']
    assert set(blocks)=={'balanced','candidate','identity','zero','plus','minus'}
    table = HERE.parents[1]/'e1-growth-readout/e1-growth-raw.csv'
    assert hashlib.sha256(table.read_bytes()).hexdigest() == 'b98bcab782a94de12616314ba634cae874f744916e71cf0d5610a88cecf271ec'
    with table.open() as source:
        reference = {(row['kernel'], int(row['history']), int(row['root']), row['generation']):
                     float(row['active_D_share']) for row in csv.DictReader(source)
                     if row['kernel'] in ('candidate','identity','balanced')}
    assert len(reference)==240
    for kernel, paired in blocks.items():
        assert len(paired)==8
        for history, pair in enumerate(paired,201):
            assert len(pair)==2
            for root, trail in enumerate(pair):
                assert set(trail)==set('34567')
                for g,row in trail.items():
                    if kernel in ('candidate','identity','balanced'):
                        assert row['share']==reference.pop((kernel,history,root,g))
                    assert abs(row['share']-row['baseline']-row['topology']-row['residual'])<1e-12
                    assert abs(row['topology'])<=row['absolute_bound']+1e-14
                    if kernel in ('identity','balanced','zero'):
                        assert row['absolute_bound']==0
    assert not reference


def test_gate():
    # Line graph of a triangle with a pendant edge, with unequal line degrees.
    adj = ((1,2,3),(0,2),(0,1,3),(0,2))
    for tags in itertools.product((0,1), repeat=4):
        for a,b in ((.25,.25),(.1,.4),(0.,0.),(.5,0.)):
            for coeff in (1.,.25,-.25,0.):
                birth = delta = turnover = 0.
                for i,z in enumerate(tags):
                    expected = z
                    for j in adj[i]:
                        w = 1/len(adj[i])
                        rev = 1/len(adj[j])
                        rate = {1.:w, .25:w/4, -.25:rev/4, 0.:(w+rev)/8}[coeff]
                        expected += rate*(tags[j]-z)
                        delta += w*(tags[j]-z)/4
                        turnover += rate*abs(tags[j]-z)/4
                    flip = b if z else a
                    birth += (.5*z+.5*(flip*(1-z)+(1-flip)*expected))/4
                x = sum(tags)/4
                assert abs(birth-x-.5*(a*(1-x)-b*x+(1-(a+b)/2)*coeff*delta+(b-a)*turnover/2))<1e-14


def test_stale_bounds():
    # Exhaust both motifs and degrees of both old endpoints. Each new pair
    # receives a weight for the case where its first edge remains untouched.
    import runpy
    patch = runpy.run_path(str(HERE/'decompose.py'))['PATCH']
    for motif in patch:
        for l,r in itertools.product((1,2,3),repeat=2):
            degree = [l,r]+[sum(v in edge for edge in motif) for v in range(2,6)]
            weight = 0.
            for u in range(2,6):
                d = degree[u]
                for edge in motif:
                    if u in edge:
                        v = sum(edge)-u
                        weight += (d-1)*(1/(d+degree[v]-2)-1/(d+1))
            assert weight <= 1+((l==1)+(r==1))/3+1e-14
    for degree in (2,3,4):
        for other_tags in itertools.product((0,1), repeat=degree-1):
            for old in (0,1):
                mismatch = .5*old+.125*(1-old)+.375*sum(other_tags)/degree
                assert mismatch <= 13/32+3/8*old
    table = list(runpy.run_path(str(HERE/'envelope.py'))['bounds']())
    assert len(table)==5
    with (HERE/'envelope.csv').open() as source:
        archived = list(csv.reader(source))[1:]
    assert len(archived)==len(table)
    for result, values in zip(table, archived):
        assert len(values)==5
        assert all(abs(float(a)-b)<1e-10 for a,b in zip(values,result))
        assert result[3]>0


def test_outward_rounding_g7():
    # Bound floating-point display independently on an integer lattice.
    # After event one, Sbar = (M + 4)/6 and Zbar = B = 0.
    scale = 10**20
    lower = upper = 3*scale//4
    z = b = 0

    def ceildiv(n, d):
        return (n+d-1)//d

    for m in range(6,6**7,5):
        lower = lower*(2*m+7)//(2*m+10)
        upper = ceildiv(upper*(2*m+7),2*m+10)
        b = ceildiv(2*m*(2*m+7)*b+9*z,4*m*(m+5))
        z = ceildiv(24*(8*m-13)*z+13*(m+4)*scale,192*m)
    assert lower-2*b >= 289555*(scale//10**8)
    assert upper+2*b <= 6177376*(scale//10**8)
