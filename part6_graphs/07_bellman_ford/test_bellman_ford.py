import random

from clrs_test_utils import load_solution

bellman_ford = load_solution(__file__, "bellman_ford").bellman_ford


def brute_shortest(n, edges, source):
    """Shortest simple-path distances by DFS enumeration (small n)."""
    adj = {i: [] for i in range(n)}
    for u, v, w in edges:
        adj[u].append((v, w))
    best = {v: float("inf") for v in range(n)}
    best[source] = 0

    def dfs(u, d, visited):
        if d < best[u]:
            best[u] = d
        for v, w in adj[u]:
            if v not in visited:
                visited.add(v)
                dfs(v, d + w, visited)
                visited.discard(v)

    dfs(source, 0, {source})
    return best


def test_clrs_example():
    # CLRS figure 24.4: vertices s=0,t=1,x=2,y=3,z=4
    edges = [
        (0, 1, 6), (0, 3, 7), (1, 2, 5), (1, 3, 8), (1, 4, -4),
        (2, 1, -2), (3, 2, -3), (3, 4, 9), (4, 0, 2), (4, 2, 7),
    ]
    dist = bellman_ford(5, edges, 0)
    assert dist == {0: 0, 1: 2, 2: 4, 3: 7, 4: -2}


def test_negative_cycle():
    edges = [(0, 1, 1), (1, 2, -1), (2, 1, -1)]
    assert bellman_ford(3, edges, 0) is None


def test_random_no_negative_cycle():
    rng = random.Random(36)
    for _ in range(300):
        n = rng.randint(1, 7)
        edges = []
        # Use non-negative weights to guarantee no negative cycle.
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.3:
                    edges.append((u, v, rng.randint(0, 10)))
        src = rng.randrange(n)
        result = bellman_ford(n, edges, src)
        assert result == brute_shortest(n, edges, src)
