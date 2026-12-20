"""Read-only REC03 audit. Run without python -O."""
import json
from itertools import product
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ARMS = ['control','topology','memory','topology_passive','memory_passive']


def audit():
    rows = json.loads((HERE/'observations.json').read_text())
    cells = {}
    for r in rows:
        key = tuple(r[k] for k in ['history','root','g','arm'])
        assert key not in cells
        g = key[2]
        diag = r['gap_diagnostic']
        assert diag['status']=='COMPUTED' and r['gap']==diag['gap'] and r['gap']>1e-12
        assert (r['n'],r['m'])==(2+4*((6**g-1)//5),6**g)==(diag['n'],diag['m'])
        assert diag['analytic_null_residual'] < 1e-12
        assert 0 <= r['f64'] <= 1
        assert len({s['sigma'] for s in diag['solves']})==2
        for s in diag['solves']:
            v0, gap = s['eigenvalues']
            assert s['status']=='COMPUTED' and abs(gap/r['gap']-1)<1e-7
            assert abs(v0)<min(1e-12,1e-4*gap)
            assert max(s['residuals'])<min(1e-10,1e-4*gap)
            assert abs(1-s['null_alignment'])<1e-10 and s['leakage']<1e-8
            assert s['orthogonality_error']<1e-10
        cells[key] = r
    order = list(product(range(1,33),range(2),range(3,6),ARMS))
    assert set(order)==set(cells)
    for h,r,g in product(range(1,33),range(2),range(3,6)):
        assert cells[h,r,g,'memory_passive']['edges_sha256']==cells[h,r,g,'control']['edges_sha256']
        if g == 3:
            for a in ('topology','memory'):
                for k in ('edges_sha256','tags_sha256'):
                    assert cells[h,r,g,a][k]==cells[h,r,g,a+'_passive'][k]
    a = np.array([[np.log(cells[k]['gap']),cells[k]['f64']] for k in order]).reshape(32,2,3,5,2)
    d = a-a[:,:,:,0:1,:]
    x = d[:,:,2,1:3,:].mean(axis=1).reshape(32,4)
    weights = np.zeros((20000,32),int)
    picks = np.random.default_rng(202612204).integers(32,size=(20000,32))
    np.add.at(weights,(np.arange(20000)[:,None],picks),1)
    bounds = np.percentile(weights@x/32,[.625,99.375],axis=0)
    signs = np.random.default_rng(202612205).integers(2,size=(100000,32))*2-1
    counts = np.sum(abs(signs@x)>=abs(x.sum(axis=0))-1e-13,axis=0)
    # F64 is a ratio of an integer number of vertices to N.
    f = a[:,:,2,:,1]*6222
    assert np.max(abs(f-np.rint(f))) < 1e-10
    integers = np.rint(f).astype('int64').sum(axis=1)
    diffs = integers[:,1:3]-integers[:,0:1]
    exact_counts = np.sum(abs(signs@diffs)>=abs(diffs.sum(axis=0)),axis=0)
    np.testing.assert_array_equal(counts[1::2],exact_counts)
    print('Exceedance counts including ties',counts)
    p = (counts+1)/100001
    holm = np.zeros(4)
    running = 0
    for j,i in enumerate(p.argsort()):
        running=max(running,p[i]*(4-j))
        holm[i]=min(1,running)
    report=json.loads((HERE/'analysis.json').read_text())
    def check(left,right):
        np.testing.assert_allclose(left,right,atol=1e-12,rtol=0)
    check(x,report['log_gap_and_f64_deltas'])
    for j,k in enumerate(['topology_log_gap','topology_f64','memory_log_gap','memory_f64']):
        transform = np.exp if j%2==0 else np.asarray
        target=report['primary'][k]
        values=transform(np.r_[x[:,j].mean(),bounds[:,j]])
        check(values,[target['estimate'],*target['interval']])
        check([p[j],holm[j]],[target['p'],target['holm']])
        check(transform(d[:,:,2,1+j//2,j%2].mean(axis=0)),target['roots'])
        assert target['shift']==bool(bounds[0,j]*bounds[1,j]>0 and holm[j]<=.05)
        print(k,values,p[j],holm[j], 'positive blocks',sum(x[:,j]>0))
    for j,g in enumerate('345'):
        for i,arm in enumerate(ARMS):
            v=report['by_generation'][g][arm]
            l,f=d[:,:,j,i].mean(axis=(0,1))
            check([np.exp(l),f],[v['gap_ratio'],v['f64_difference']])
    print('Verified',len(cells),'records')


if __name__=='__main__':
    audit()
