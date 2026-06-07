import random

from clrs_test_utils import load_solution

dag_shortest_paths = load_solution(__file__, "dag_shortest_paths").dag_shortest_paths


def brute(graph, source):
    best = {v: float("inf") for v in graph}
    best[source] = 0

    def dfs(u, d):
        if d < best[u]:
            best[u] = d
        for v, w in graph[u]:
            dfs(v, d + w)

    dfs(source, 0)
    return best


def test_simple():
    graph = {
        0: [(1, 5), (2, 3)],
        1: [(2, 2), (3, 6)],
        2: [(3, 7), (4, 4), (5, 2)],
        3: [(4, -1), (5, 1)],
        4: [(5, -2)],
        5: [],
    }
    dist = dag_shortest_paths(graph, 1)
    assert dist == brute(graph, 1)


def test_random_dags():
    rng = random.Random(37)
    for _ in range(200):
        n = rng.randint(1, 12)
        graph = {i: [] for i in range(n)}
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.3:
                    graph[a].append((b, rng.randint(-5, 10)))
        src = rng.randrange(n)
        assert dag_shortest_paths(graph, src) == brute(graph, src)
