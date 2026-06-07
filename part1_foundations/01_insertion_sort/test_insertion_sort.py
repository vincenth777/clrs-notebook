import random

from clrs_test_utils import load_solution

mod = load_solution(__file__, "insertion_sort")
insertion_sort = mod.insertion_sort


def test_empty():
    assert insertion_sort([]) == []


def test_single():
    assert insertion_sort([42]) == [42]


def test_basic():
    assert insertion_sort([5, 2, 4, 6, 1, 3]) == [1, 2, 3, 4, 5, 6]


def test_duplicates_and_negatives():
    assert insertion_sort([3, -1, 3, 0, -1, 2]) == [-1, -1, 0, 2, 3, 3]


def test_already_sorted():
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_reverse_sorted():
    assert insertion_sort([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_in_place_returns_same_object():
    a = [3, 1, 2]
    result = insertion_sort(a)
    assert result is a


def test_random_matches_builtin():
    rng = random.Random(0)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 30))]
        assert insertion_sort(list(data)) == sorted(data)
