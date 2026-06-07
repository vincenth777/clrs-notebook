import random

from clrs_test_utils import load_solution

dijkstra = load_solution(__file__, "dijkstra").dijkstra


def bellman_ford(graph, source):
    dist = {v: float("inf") for v in graph}
    dist[source] = 0
    for _ in range(len(graph) - 1):
        for u in graph:
            if dist[u] == float("inf"):
                continue
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
    return dist


def test_clrs_example():
    graph = {
        0: [(1, 10), (3, 5)],
        1: [(2, 1), (3, 2)],
        2: [(4, 4)],
        3: [(1, 3), (2, 9), (4, 2)],
        4: [(0, 7), (2, 6)],
    }
    assert dijkstra(graph, 0) == {0: 0, 1: 8, 2: 9, 3: 5, 4: 7}


def test_random():
    rng = random.Random(38)
    for _ in range(300):
        n = rng.randint(1, 12)
        graph = {i: [] for i in range(n)}
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.3:
                    graph[u].append((v, rng.randint(0, 15)))
        src = rng.randrange(n)
        assert dijkstra(graph, src) == bellman_ford(graph, src)
