import random
from functools import lru_cache

from clrs_test_utils import load_solution

max_bipartite_matching = load_solution(__file__, "bipartite_matching").max_bipartite_matching


def brute(adj, n_left, n_right):
    @lru_cache(None)
    def rec(u, used_mask):
        if u == n_left:
            return 0
        best = rec(u + 1, used_mask)  # skip u
        for v in adj.get(u, []):
            if not (used_mask >> v) & 1:
                best = max(best, 1 + rec(u + 1, used_mask | (1 << v)))
        return best

    return rec(0, 0)


def test_perfect_matching():
    adj = {0: [0, 1], 1: [0, 2], 2: [1, 2]}
    assert max_bipartite_matching(adj, 3, 3) == 3


def test_limited():
    adj = {0: [0], 1: [0], 2: [0]}
    assert max_bipartite_matching(adj, 3, 1) == 1


def test_empty():
    assert max_bipartite_matching({}, 0, 0) == 0


def test_random():
    rng = random.Random(43)
    for _ in range(300):
        n_left = rng.randint(0, 6)
        n_right = rng.randint(0, 6)
        adj = {}
        for u in range(n_left):
            adj[u] = [v for v in range(n_right) if rng.random() < 0.4]
        assert max_bipartite_matching(adj, n_left, n_right) == brute(
            tuple_adj(adj, n_left), n_left, n_right
        )


def tuple_adj(adj, n_left):
    # convert lists to tuples so brute's lru_cache works
    return {u: tuple(adj.get(u, [])) for u in range(n_left)}
