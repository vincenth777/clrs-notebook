import random

from clrs_test_utils import load_solution

heapsort = load_solution(__file__, "heapsort").heapsort


def test_basic():
    assert heapsort([5, 2, 4, 7, 1, 3, 2, 6]) == [1, 2, 2, 3, 4, 5, 6, 7]


def test_edge():
    assert heapsort([]) == []
    assert heapsort([1]) == [1]


def test_in_place():
    a = [3, 1, 2]
    assert heapsort(a) is a


def test_random():
    rng = random.Random(4)
    for _ in range(200):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert heapsort(list(data)) == sorted(data)
