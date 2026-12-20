"""Independent native random-walk and cache scope parity."""
from contextlib import ExitStack
import numpy as np
import pytest
from bounded_cache import install
import scaling_exact_optimizations as exact
import scaling


@pytest.mark.parametrize("edges",[
    [(i,i+1) for i in range(47)],
    [(i,(i+1)%48) for i in range(48)],
    [(0,i) for i in range(1,48)]
])
def test_full_walk_bundle_preserves_rng_and_arrays(edges):
    edges=np.asarray(edges)
    n=int(edges.max())+1
    seed=[0x4e334247,77,1]
    ref=exact.reference_walk_bundle(n,scaling._adjacency(n,edges),np.random.default_rng(seed))
    with ExitStack() as stack:
        stats=install(stack)
        adj=scaling._adjacency(n,edges)
        value=exact.reference_walk_bundle(n,adj,np.random.default_rng(seed))
        assert stats["peak_entries"]<=scaling.SOURCES
        assert stats["peak_cache_bytes"]<=scaling.SOURCES*n*4
        assert stats["uniform_cache_cleared"]
        assert stats["cache_hits"]>=len(ref["sources"])*2
        for key in ref:
            if isinstance(ref[key],np.ndarray):
                assert ref[key].tobytes()==value[key].tobytes()
            else:
                assert ref[key]==value[key]


def test_nonprimary_scope_and_repeated_sources():
    edges=np.asarray([(0,1),(1,2),(2,3)])
    other=np.asarray([(0,1),(0,2),(0,3)])
    native=scaling._adjacency(4,other)
    expected=scaling._distances(native,0)
    with ExitStack() as stack:
        stats=install(stack)
        first=scaling._adjacency(4,edges)
        assert scaling._adjacency(4,edges) is first
        nonprimary=scaling._adjacency(4,other)
        assert nonprimary is not first
        assert np.array_equal(scaling._distances(nonprimary,0),expected)
        assert stats["nonprimary_distance_fallbacks"]==1
        scaling._ball_counts(first,[0,0,1],[1,2])
        assert stats["peak_entries"]==2
