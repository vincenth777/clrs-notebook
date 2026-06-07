import random

from clrs_test_utils import load_solution

kruskal = load_solution(__file__, "kruskal").kruskal


def brute_mst_weight(n, edges):
    # Prim's as an independent reference.
    import heapq

    adj = {i: [] for i in range(n)}
    for u, v, w in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))
    visited = [False] * n
    heap = [(0, 0)]
    total = 0
    seen = 0
    while heap and seen < n:
        w, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total += w
        seen += 1
        for nw, v in adj[u]:
            if not visited[v]:
                heapq.heappush(heap, (nw, v))
    return total


def test_clrs_example():
    edges = [
        (0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7),
        (2, 8, 2), (2, 5, 4), (3, 4, 9), (3, 5, 14), (4, 5, 10),
        (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7),
    ]
    assert kruskal(9, edges) == 37


def test_random_connected():
    rng = random.Random(34)
    for _ in range(200):
        n = rng.randint(2, 15)
        edges = []
        # spanning path to ensure connectivity
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(1, 20)))
        for _ in range(rng.randint(0, n * 2)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                edges.append((u, v, rng.randint(1, 20)))
        assert kruskal(n, edges) == brute_mst_weight(n, edges)
