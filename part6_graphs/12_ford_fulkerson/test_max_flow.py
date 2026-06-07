import itertools
import random

from clrs_test_utils import load_solution

max_flow = load_solution(__file__, "max_flow").max_flow


def min_cut_bruteforce(n, edges, source, sink):
    others = [v for v in range(n) if v not in (source, sink)]
    best = float("inf")
    for r in range(len(others) + 1):
        for subset in itertools.combinations(others, r):
            S = {source} | set(subset)
            cut = 0
            for u, v, c in edges:
                if u in S and v not in S:
                    cut += c
            best = min(best, cut)
    return best


def test_clrs_example():
    edges = [
        (0, 1, 16), (0, 2, 13), (1, 3, 12), (2, 1, 4),
        (3, 2, 9), (2, 4, 14), (4, 3, 7), (3, 5, 20), (4, 5, 4),
    ]
    assert max_flow(6, edges, 0, 5) == 23


def test_no_path():
    edges = [(0, 1, 5)]
    assert max_flow(3, edges, 0, 2) == 0


def test_random_matches_min_cut():
    rng = random.Random(42)
    for _ in range(150):
        n = rng.randint(2, 7)
        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.4:
                    edges.append((u, v, rng.randint(0, 10)))
        source, sink = 0, n - 1
        assert max_flow(n, edges, source, sink) == min_cut_bruteforce(
            n, edges, source, sink
        )
