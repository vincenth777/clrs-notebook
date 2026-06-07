import heapq
import random

from clrs_test_utils import load_solution

floyd_warshall = load_solution(__file__, "floyd_warshall").floyd_warshall


def dijkstra_matrix(n, edges):
    adj = {i: [] for i in range(n)}
    for u, v, w in edges:
        adj[u].append((v, w))
    matrix = []
    for s in range(n):
        dist = [float("inf")] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(heap, (d + w, v))
        matrix.append(dist)
    return matrix


def test_negative_edges_no_cycle():
    edges = [(0, 1, 3), (0, 2, 8), (1, 3, 1), (2, 1, 4), (3, 2, -5), (3, 0, 2)]
    dist = floyd_warshall(4, edges)
    assert dist[0][2] == -1  # 0->1->3->2 = 3+1-5
    assert dist[0][0] == 0


def test_random_non_negative():
    rng = random.Random(39)
    for _ in range(150):
        n = rng.randint(1, 10)
        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.3:
                    edges.append((u, v, rng.randint(0, 15)))
        assert floyd_warshall(n, edges) == dijkstra_matrix(n, edges)
