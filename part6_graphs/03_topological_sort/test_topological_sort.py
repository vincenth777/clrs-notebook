import random

from clrs_test_utils import load_solution

topological_sort = load_solution(__file__, "topological_sort").topological_sort


def is_valid_topo(graph, order):
    assert sorted(order) == sorted(graph)
    pos = {v: i for i, v in enumerate(order)}
    for u in graph:
        for v in graph[u]:
            if pos[u] >= pos[v]:
                return False
    return True


def test_simple():
    graph = {"shirt": ["tie"], "tie": ["jacket"], "jacket": [], "socks": ["shoes"], "shoes": []}
    assert is_valid_topo(graph, topological_sort(graph))


def test_random_dags():
    rng = random.Random(32)
    for _ in range(200):
        n = rng.randint(1, 15)
        perm = list(range(n))
        rng.shuffle(perm)
        graph = {i: [] for i in range(n)}
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.2:
                    graph[perm[a]].append(perm[b])
        assert is_valid_topo(graph, topological_sort(graph))
