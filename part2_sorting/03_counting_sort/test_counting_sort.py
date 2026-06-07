import random

from clrs_test_utils import load_solution

counting_sort = load_solution(__file__, "counting_sort").counting_sort


def test_basic():
    assert counting_sort([2, 5, 3, 0, 2, 3, 0, 3]) == [0, 0, 2, 2, 3, 3, 3, 5]


def test_empty():
    assert counting_sort([]) == []


def test_explicit_k():
    assert counting_sort([1, 4, 1, 2, 7, 5, 2], k=7) == [1, 1, 2, 2, 4, 5, 7]


def test_random():
    rng = random.Random(6)
    for _ in range(200):
        data = [rng.randint(0, 30) for _ in range(rng.randint(0, 40))]
        assert counting_sort(list(data)) == sorted(data)
