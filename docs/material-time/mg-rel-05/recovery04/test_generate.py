"""Synthetic-only tests on streams disjoint from recorded histories."""
from pathlib import Path
import sys
import pytest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from recovery04 import generate as gen


def synthetic(h, root):
    with gen.patch.object(gen.rec,'NS',gen.NS):
        draws = gen.rec.Draws.make(h)
        base = gen.rec.Growth(root)
        base.grow(draws, 3)
        return base, draws


@pytest.mark.parametrize('root',[0,1])
def test_synthetic_shocks(root):
    for h in range(10001,10017):
        base, draws = synthetic(h,root)
        graphs, info = gen.shock(base,h)
        assert info == gen.shock(base,h)[1]
        for kind in ('local','far'):
            graph = graphs[kind]
            assert graph.tags == base.tags
            assert np.array_equal(np.bincount(np.ravel(graph.edges)), np.bincount(np.ravel(base.edges)))
            assert len({tuple(sorted(e)) for e in graph.edges})==216
            assert gen.connected_components(gen.matrix(graph.edges,174),directed=False,return_labels=False)==1
            switches = info[kind]['switches']
            slots = [slot for switch in switches for slot in switch['slots']]
            assert len(set(slots)) == len(slots) == 22
            assert set(slots)=={i for i in range(216) if base.edges[i]!=graph.edges[i]}
            valid = (lambda d: 2 <= d <= 4) if kind=='local' else (lambda d: d >= 10)
            assert all(valid(d) for s in switches for d in s['distances'])
            assert graph.edges == graphs[kind+'_passive'].edges


def test_replay_slots_and_tags():
    base, draws = synthetic(10017,0)
    graphs, _ = gen.shock(base,10017)
    base.grow(draws,4)
    for arm in ('local_passive','far_passive'):
        graph = graphs[arm]
        graph.grow(draws,4,base.births)
        assert graph.tags == base.tags
        assert graph.births == base.births
        assert graph.edges != base.edges


def test_no_fallback_on_exhaustion():
    base, _ = synthetic(10018,1)
    pairs, order = gen.priority(10018,216)
    with pytest.raises(RuntimeError, match='insufficient local'):
        gen.switch(base,'local',None,pairs,order[:0])
