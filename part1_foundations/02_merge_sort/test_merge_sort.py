import random

from clrs_test_utils import load_solution

merge_sort = load_solution(__file__, "merge_sort").merge_sort


def test_empty_and_single():
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]


def test_basic():
    assert merge_sort([5, 2, 4, 7, 1, 3, 2, 6]) == [1, 2, 2, 3, 4, 5, 6, 7]


def test_does_not_mutate_input():
    a = [3, 1, 2]
    merge_sort(a)
    assert a == [3, 1, 2]


def test_random_matches_builtin():
    rng = random.Random(1)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert merge_sort(list(data)) == sorted(data)
