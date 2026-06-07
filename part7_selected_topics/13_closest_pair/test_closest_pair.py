import math
import random

from clrs_test_utils import load_solution

closest_pair = load_solution(__file__, "closest_pair").closest_pair


def brute(points):
    best = float("inf")
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            best = min(best, math.dist(points[i], points[j]))
    return best


def test_simple():
    pts = [(0, 0), (3, 4), (1, 1), (5, 5)]
    assert math.isclose(closest_pair(pts), math.sqrt(2))


def test_random():
    rng = random.Random(61)
    for _ in range(300):
        n = rng.randint(2, 40)
        pts = [(rng.randint(0, 100), rng.randint(0, 100)) for _ in range(n)]
        assert math.isclose(closest_pair(pts), brute(pts), rel_tol=1e-9, abs_tol=1e-9)
