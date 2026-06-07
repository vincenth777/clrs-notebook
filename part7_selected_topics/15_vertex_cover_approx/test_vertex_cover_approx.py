import itertools
import random

from clrs_test_utils import load_solution

approx_vertex_cover = load_solution(__file__, "vertex_cover_approx").approx_vertex_cover


def is_cover(edges, cover):
    return all(u in cover or v in cover for u, v in edges)


def optimal_cover_size(n, edges):
    for k in range(n + 1):
        for subset in itertools.combinations(range(n), k):
            if is_cover(edges, set(subset)):
                return k
    return n


def test_valid_and_within_ratio():
    rng = random.Random(63)
    for _ in range(300):
        n = rng.randint(1, 8)
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.4:
                    edges.append((u, v))
        cover = approx_vertex_cover(n, edges)
        assert is_cover(edges, cover)
        opt = optimal_cover_size(n, edges)
        assert len(cover) <= 2 * opt
