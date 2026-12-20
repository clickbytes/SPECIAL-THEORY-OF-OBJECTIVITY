"""Small synthetic histories disjoint from recorded REC01 histories."""
from pathlib import Path
import sys
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import experiment as rec


@pytest.mark.parametrize('root', [0, 1])
def test_control_reproduces_native(root):
    draws = rec.Draws.make(10001)
    graph = rec.Growth(root)
    native = rec.m.TrackedGraph(root)
    for t in range(260):
        i = int(draws.slots[t])
        edge = native.edges[i]
        birth = native.tags[edge]
        if draws.inherit[t] >= .50:
            if draws.innovate[t] < .25:
                birth = 1 - birth
            elif native.neighbors(edge):
                neighbors = sorted(native.neighbors(edge))
                birth = native.tags[neighbors[int(draws.neighbor[t]*len(neighbors))]]
        native.replace(i, birth)
        graph.step(draws)
        assert graph.edges == native.edges
        assert graph.tags == [native.tags[e] for e in native.edges]


def test_shocks_and_replay():
    draws = rec.Draws.make(10002)
    graph = rec.Growth(1)
    graph.grow(draws, 3)
    branches, info = rec.shock(graph, 10002)
    assert len(set(np.ravel(info['slots']))) == 22
    assert branches['memory'].edges == graph.edges
    assert sorted(branches['memory'].tags) == sorted(graph.tags)
    assert branches['topology'].tags == graph.tags
    assert np.array_equal(np.bincount(np.ravel(graph.edges)),
                          np.bincount(np.ravel(branches['topology'].edges)))
    for branch in branches.values():
        rec.CORE.adjacency(branch.edges, len(branch.incident))
    graph.grow(draws, 5)
    for arm in ('memory_passive', 'topology_passive'):
        branches[arm].grow(draws, 5, graph.births)
        assert branches[arm].births == graph.births
    assert branches['memory_passive'].edges == graph.edges
    assert branches['topology_passive'].tags == graph.tags
