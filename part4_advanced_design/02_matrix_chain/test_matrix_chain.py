import random
from functools import lru_cache

from clrs_test_utils import load_solution

matrix_chain_order = load_solution(__file__, "matrix_chain").matrix_chain_order


def brute(dims):
    n = len(dims) - 1

    @lru_cache(None)
    def cost(i, j):
        if i == j:
            return 0
        return min(
            cost(i, k) + cost(k + 1, j) + dims[i - 1] * dims[k] * dims[j]
            for k in range(i, j)
        )

    if n <= 1:
        return 0
    return cost(1, n)


def test_clrs_example():
    # A1:30x35 A2:35x15 A3:15x5 A4:5x10 A5:10x20 A6:20x25
    dims = [30, 35, 15, 5, 10, 20, 25]
    assert matrix_chain_order(dims) == 15125


def test_single_matrix():
    assert matrix_chain_order([10, 20]) == 0


def test_random():
    rng = random.Random(18)
    for _ in range(200):
        k = rng.randint(1, 7)
        dims = [rng.randint(1, 30) for _ in range(k + 1)]
        assert matrix_chain_order(dims) == brute(tuple(dims))
