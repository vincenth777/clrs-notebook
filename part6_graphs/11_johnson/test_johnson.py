import random

from clrs_test_utils import load_solution

johnson = load_solution(__file__, "johnson").johnson


def floyd(n, edges):
    INF = float("inf")
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
    for k in range(n):
        for i in range(n):
            if dist[i][k] == INF:
                continue
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


def test_negative_cycle():
    edges = [(0, 1, 1), (1, 2, -3), (2, 0, 1)]
    assert johnson(3, edges) is None


def test_random_non_negative():
    rng = random.Random(40)
    for _ in range(120):
        n = rng.randint(1, 9)
        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.3:
                    edges.append((u, v, rng.randint(0, 15)))
        assert johnson(n, edges) == floyd(n, edges)


def test_random_negative_dag():
    rng = random.Random(41)
    for _ in range(120):
        n = rng.randint(1, 9)
        edges = []
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.4:
                    edges.append((a, b, rng.randint(-8, 10)))
        assert johnson(n, edges) == floyd(n, edges)
