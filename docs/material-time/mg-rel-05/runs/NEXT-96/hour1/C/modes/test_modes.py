"""ARC-C3 failure controls and closed-form low spectra."""
import numpy as np
from solver import aligned_basis,clear,spectrum
from measure import analyze


def test_cycle_boundary():
    n = 64
    edges = np.array([(i,(i+1)%n) for i in range(n)])
    _,solve = spectrum(edges,n)
    np.testing.assert_allclose(solve['values'],np.sort(1-np.cos(2*np.pi*np.arange(n)/n))[1:10],atol=1e-12)
    assert solve['overlap']['1'] is None
    assert min(solve['overlap'][k] for k in ('2','4','8'))>1-1e-12


def test_angular_coordinates():
    eye = np.eye(4)
    rotation = np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
    a = eye[:,:2]
    assert abs(aligned_basis(a,a@rotation)-1)<1e-12
    assert aligned_basis(a,eye[:,1:3])==.5
    assert aligned_basis(a,eye[:,2:])==0


def test_nearly_equal_or_noisy_boundary():
    assert not clear([1.,1.+1e-8],[0.,0.],1)
    assert not clear([1.,1.001],[1e-5,1e-5],1)
    assert clear([1.,1.001],[1e-9,1e-9],1)


def test_partial_overlap_block():
    def mock(values):
        return dict(values=values,second=values,residuals=[1e-12]*9,second_residuals=[1e-12]*9,
                    overlap={'1':1.,'2':1.,'4':1.,'8':1.},relative_delta=1e-12)
    roots = dict(local=mock(list(range(1,10))),far=mock([i*2 for i in range(1,10)]),
                 spans={'1':None,'2':.8,'4':.9,'8':1.})
    rows = [dict(h=h,roots=[roots]*2,seconds=1.,hwm_kib=1.) for h in range(1,33)]
    result = analyze(rows)
    assert len(result['missing']['1'])==64
    assert 'overlap_1' not in result['results']
    assert len(result['results'])==26
    np.testing.assert_allclose(result['results']['relative_8']['simultaneous'],[1,1])
