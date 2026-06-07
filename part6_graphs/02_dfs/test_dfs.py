import random

from clrs_test_utils import load_solution

dfs = load_solution(__file__, "dfs").dfs


def check(graph):
    times = dfs(graph)
    n = len(graph)
    assert set(times) == set(graph)
    # discovery before finish
    for u, (d, f) in times.items():
        assert d < f
    # timestamps are exactly 1..2n
    allts = []
    for d, f in times.values():
        allts.extend([d, f])
    assert sorted(allts) == list(range(1, 2 * n + 1))
    # parenthesis theorem: intervals nested or disjoint
    verts = list(times)
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            du, fu = times[verts[i]]
            dv, fv = times[verts[j]]
            disjoint = fu < dv or fv < du
            nested = (du < dv and fv < fu) or (dv < du and fu < fv)
            assert disjoint or nested
    # every edge respects DFS structure (no improper overlap)
    for u in graph:
        for v in graph[u]:
            du, fu = times[u]
            dv, fv = times[v]
            assert not (du < dv < fu < fv)
    return times


def test_simple_chain():
    graph = {0: [1], 1: [2], 2: []}
    times = dfs(graph)
    assert times[0][0] == 1
    assert times[0][1] == 6  # finishes last


def test_random():
    rng = random.Random(31)
    for _ in range(200):
        n = rng.randint(1, 12)
        graph = {i: [] for i in range(n)}
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.25:
                    graph[u].append(v)
        check(graph)
