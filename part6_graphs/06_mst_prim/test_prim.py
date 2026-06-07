import random

from clrs_test_utils import load_solution

prim = load_solution(__file__, "prim").prim


def kruskal_weight(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
    return total


def test_clrs_example():
    edges = [
        (0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7),
        (2, 8, 2), (2, 5, 4), (3, 4, 9), (3, 5, 14), (4, 5, 10),
        (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7),
    ]
    assert prim(9, edges) == 37


def test_random_connected():
    rng = random.Random(35)
    for _ in range(200):
        n = rng.randint(2, 15)
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(1, 20)))
        for _ in range(rng.randint(0, n * 2)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                edges.append((u, v, rng.randint(1, 20)))
        assert prim(n, edges) == kruskal_weight(n, edges)
