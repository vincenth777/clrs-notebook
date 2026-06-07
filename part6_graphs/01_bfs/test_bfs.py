import random
from collections import deque

from clrs_test_utils import load_solution

bfs = load_solution(__file__, "bfs").bfs


def reference(graph, source):
    dist = {source: 0}
    q = deque([source])
    while q:
        u = q.popleft()
        for v in graph.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def test_simple():
    graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
    assert bfs(graph, 0) == {0: 0, 1: 1, 2: 1, 3: 2}


def test_unreachable_absent():
    graph = {0: [1], 1: [], 2: [3], 3: []}
    assert bfs(graph, 0) == {0: 0, 1: 1}


def test_random():
    rng = random.Random(30)
    for _ in range(200):
        n = rng.randint(1, 12)
        graph = {i: [] for i in range(n)}
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.25:
                    graph[u].append(v)
        src = rng.randrange(n)
        assert bfs(graph, src) == reference(graph, src)
