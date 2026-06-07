import random

from clrs_test_utils import load_solution

randomized_select = load_solution(__file__, "randomized_select").randomized_select


def test_min_max_median():
    a = [3, 1, 4, 1, 5, 9, 2, 6]
    s = sorted(a)
    assert randomized_select(a, 1) == s[0]
    assert randomized_select(a, len(a)) == s[-1]
    assert randomized_select(a, 4) == s[3]


def test_does_not_mutate_input():
    a = [5, 2, 8, 1]
    randomized_select(a, 2)
    assert a == [5, 2, 8, 1]


def test_all_ranks():
    a = [7, 2, 9, 4, 4, 1, 8]
    s = sorted(a)
    for i in range(1, len(a) + 1):
        assert randomized_select(list(a), i) == s[i - 1]


def test_random():
    rng = random.Random(9)
    for _ in range(200):
        a = [rng.randint(-50, 50) for _ in range(rng.randint(1, 30))]
        s = sorted(a)
        i = rng.randint(1, len(a))
        assert randomized_select(list(a), i) == s[i - 1]
