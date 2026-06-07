import random

from clrs_test_utils import load_solution

quicksort = load_solution(__file__, "quicksort").quicksort


def test_basic():
    assert quicksort([5, 2, 4, 7, 1, 3, 2, 6]) == [1, 2, 2, 3, 4, 5, 6, 7]


def test_edge():
    assert quicksort([]) == []
    assert quicksort([1]) == [1]


def test_in_place():
    a = [3, 1, 2]
    assert quicksort(a) is a


def test_sorted_and_reverse_inputs():
    assert quicksort(list(range(50))) == list(range(50))
    assert quicksort(list(range(50, 0, -1))) == list(range(1, 51))


def test_random():
    rng = random.Random(5)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert quicksort(list(data)) == sorted(data)
