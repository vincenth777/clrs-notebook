import itertools
import math
import random

from clrs_test_utils import load_solution

greedy_set_cover = load_solution(__file__, "set_cover_approx").greedy_set_cover


def optimal_cover_size(universe, subsets):
    universe = set(universe)
    for k in range(1, len(subsets) + 1):
        for combo in itertools.combinations(range(len(subsets)), k):
            union = set()
            for i in combo:
                union |= subsets[i]
            if universe <= union:
                return k
    return len(subsets)


def test_clrs_example():
    universe = set(range(1, 13))
    subsets = [
        {1, 2, 3, 4, 5, 6},
        {5, 6, 8, 9},
        {1, 4, 7, 10},
        {2, 5, 7, 8, 11},
        {3, 6, 9, 12},
        {10, 11},
    ]
    chosen = greedy_set_cover(universe, subsets)
    union = set()
    for i in chosen:
        union |= subsets[i]
    assert universe <= union


def test_valid_and_within_ratio():
    rng = random.Random(65)
    for _ in range(200):
        n = rng.randint(1, 10)
        universe = set(range(n))
        subsets = []
        # guarantee coverage with singletons available
        for x in range(n):
            subsets.append({x})
        for _ in range(rng.randint(0, 6)):
            subsets.append({rng.randrange(n) for _ in range(rng.randint(1, n))})
        chosen = greedy_set_cover(universe, subsets)
        union = set()
        for i in chosen:
            union |= subsets[i]
        assert universe <= union
        opt = optimal_cover_size(universe, subsets)
        harmonic = sum(1.0 / i for i in range(1, n + 1)) if n > 0 else 1.0
        assert len(chosen) <= opt * harmonic + 1e-9 or len(chosen) <= opt * math.ceil(harmonic)
