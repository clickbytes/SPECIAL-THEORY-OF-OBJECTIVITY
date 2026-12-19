"""Tiny deterministic checks of the local rule; no geometry or spectral runs."""
import numpy as np
import successor as s


def test_local_kernel_and_conditional_drift():
    graph = s.TaggedGraph(1)
    graph.replace(0, 1)
    graph.replace(2, 0)
    graph.replace(5, 1)
    graph.check()
    M = len(graph.edges)
    idx = {edge: i for i, edge in enumerate(graph.edges)}
    tags = np.array([graph.tags[e] for e in graph.edges])
    unbalanced = np.zeros((M, M))
    balanced = unbalanced.copy()
    for i, edge in enumerate(graph.edges):
        adjacent = graph.neighbors(edge)
        if not adjacent:
            unbalanced[i, i] = balanced[i, i] = 1
            continue
        for f in adjacent:
            j = idx[f]
            unbalanced[i, j] = 1 / len(adjacent)
            balanced[i, j] = 1 / max(len(adjacent), graph.line_degree(f))
        balanced[i, i] = 1 - balanced[i].sum()
    np.testing.assert_allclose(unbalanced.sum(axis=1), 1)
    np.testing.assert_allclose(balanced.sum(axis=0), 1)
    np.testing.assert_allclose(balanced, balanced.T)
    assert np.isclose(((unbalanced @ tags)-tags).mean(), graph.delta)
    x = tags.mean()
    for kernel, d in ((unbalanced, graph.delta), (balanced, 0), (np.eye(M), 0)):
        q, epsilon = .75, .10
        birth = q*tags + (1-q)*(epsilon*(1-tags) + (1-epsilon)*kernel@tags)
        exact = ((M*x-tags+6*birth)/(M+5)).mean()-x
        formula = 6*(1-q)*((1-epsilon)*d+epsilon*(1-2*x))/(M+5)
        assert np.isclose(exact, formula)


def test_absorbing_roots_and_exact_stage_prefixes():
    small = (6, 14, 30, 50)
    for root in s.ROOTS:
        for branch in s.BRANCHES[:3]:
            for pair in ((100, 10), (75, 0)):
                for _, _, events, local in s.growth(pair, root, 121, branch, targets=small):
                    assert all(events == root)
                    assert local["active_D_share"] == root
                    assert local["delta"] == 0
        for pair in s.PAIRS:
            for branch in s.BRANCHES[:3]:
                short = list(s.growth(pair, root, 121, branch, targets=small[:3]))[-1]
                long = list(s.growth(pair, root, 121, branch, targets=small))
                assert short[1] == long[2][1]
                np.testing.assert_array_equal(short[2], long[2][2])
                assert short[3] == long[2][3]
            original = list(s.growth(pair, root, 121, "candidate", targets=small))[-1][2]
            shuffled = s.matched_sequence(original, 121, small)
            start = 0
            for target in small:
                stop = (target-2)//4
                assert shuffled[start:stop].sum() == original[start:stop].sum()
                start = stop
            result = list(s.growth(pair, root, 121, "shuffle", shuffled, small))[-1][2]
            np.testing.assert_array_equal(result, shuffled)


def test_task_counts():
    tasks = list(s.tasks())
    assert len(tasks) == len(set(tasks)) == 204
    assert sum(len(list(s.expected_paths(*task, 6))) for task in tasks) == 1632
    assert sum(len(list(s.expected_paths(*task, 7))) for task in tasks) == 2040
