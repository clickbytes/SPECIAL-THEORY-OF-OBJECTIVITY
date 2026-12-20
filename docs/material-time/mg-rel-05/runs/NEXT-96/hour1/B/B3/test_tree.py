"""Small deterministic adversarial replacements, without continuation RNGs."""
from pathlib import Path
import sys
import itertools
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core
import independent
from score import holm


def test_repeated_last_and_internal_slots():
    with core.build() as lib, np.load(core.SNAP) as archive:
        _,_,n,cuts = core.load(1,0,archive)
        starts=[archive['h1_r0_g3_'+name+'_passive_edges'].tolist() for name in ('local','far')]
        for choices in ([215,220,225,230],[0,215,220,225],[4,217,220,226],[30,30,30,30]):
            slots=np.array(choices,dtype=np.int32)
            for tags in itertools.product((0,1),repeat=4):
                result=np.zeros(4,dtype=np.int64)
                lib.contract(4,slots,np.array(tags,dtype=np.uint8),n,cuts,result)
                for arm,original in enumerate(starts):
                    edges=original.copy()
                    for j,(s,y) in enumerate(zip(choices,tags)):
                        u,v=edges[s]
                        edges[s]=edges[-1]
                        edges.pop()
                        edges.extend(independent.expand(u,v,174+j*4,y))
                    brute=core.deletion(edges)[0]
                    assert [brute['B'],brute['S']]==result[2*arm:2*arm+2].tolist()
                    assert independent.solve(edges,190)==(brute['B'],brute['S'])


def test_holm_unsorted_ties():
    np.testing.assert_allclose(holm(np.array([.03,.01,.9,.03])),[.09,.04,.9,.09])


def test_cut_normalization():
    # Path with four vertices has side volumes 1,3,5. The cycle has no bridges.
    path=[(0,1),(1,2),(2,3)]
    assert independent.solve(path,4)==(3,19)
    assert independent.solve(path+[(3,0)],4)==(0,0)
