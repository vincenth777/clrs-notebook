import random

from clrs_test_utils import load_solution

scc = load_solution(__file__, "strongly_connected_components").strongly_connected_components


def reachable(graph):
    nodes = list(graph)
    reach = {u: set([u]) for u in nodes}
    changed = True
    while changed:
        changed = False
        for u in nodes:
            for v in graph[u]:
                if not reach[v] <= reach[u]:
                    reach[u] |= reach[v]
                    changed = True
    return reach


def expected_sccs(graph):
    reach = reachable(graph)
    seen = set()
    comps = set()
    for u in graph:
        if u in seen:
            continue
        comp = frozenset(v for v in graph if v in reach[u] and u in reach[v])
        comps.add(comp)
        seen |= comp
    return comps


def check(graph):
    result = scc(graph)
    got = set(result)
    # partition check
    union = set()
    for c in result:
        assert not (union & c)
        union |= c
    assert union == set(graph)
    assert got == expected_sccs(graph)


def test_simple():
    graph = {1: [2], 2: [3], 3: [1], 4: [3]}
    check(graph)


def test_random():
    rng = random.Random(33)
    for _ in range(200):
        n = rng.randint(1, 10)
        graph = {i: [] for i in range(n)}
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.3:
                    graph[u].append(v)
        check(graph)
