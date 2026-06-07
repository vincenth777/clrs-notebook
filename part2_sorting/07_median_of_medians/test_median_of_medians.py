import random

from clrs_test_utils import load_solution

select = load_solution(__file__, "median_of_medians").select


def test_all_ranks():
    a = [7, 2, 9, 4, 4, 1, 8, 3, 6, 5, 0, 11, 10]
    s = sorted(a)
    for i in range(1, len(a) + 1):
        assert select(list(a), i) == s[i - 1]


def test_does_not_mutate_input():
    a = [5, 2, 8, 1]
    select(a, 2)
    assert a == [5, 2, 8, 1]


def test_random():
    rng = random.Random(10)
    for _ in range(200):
        a = [rng.randint(-50, 50) for _ in range(rng.randint(1, 60))]
        s = sorted(a)
        i = rng.randint(1, len(a))
        assert select(list(a), i) == s[i - 1]
