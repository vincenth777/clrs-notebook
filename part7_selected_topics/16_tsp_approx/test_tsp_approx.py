import itertools
import math
import random

from clrs_test_utils import load_solution

approx_tsp_tour = load_solution(__file__, "tsp_approx").approx_tsp_tour


def tour_cost(tour, dist):
    return sum(dist[tour[i]][tour[(i + 1) % len(tour)]] for i in range(len(tour)))


def optimal_cost(n, dist):
    best = float("inf")
    for perm in itertools.permutations(range(1, n)):
        tour = [0] + list(perm)
        best = min(best, tour_cost(tour, dist))
    return best


def metric_matrix(points):
    n = len(points)
    return [[math.dist(points[i], points[j]) for j in range(n)] for i in range(n)]


def test_valid_and_within_ratio():
    rng = random.Random(64)
    for _ in range(80):
        n = rng.randint(2, 7)
        points = [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(n)]
        dist = metric_matrix(points)
        tour = approx_tsp_tour(n, dist)
        assert sorted(tour) == list(range(n))
        assert tour_cost(tour, dist) <= 2 * optimal_cost(n, dist) + 1e-9
