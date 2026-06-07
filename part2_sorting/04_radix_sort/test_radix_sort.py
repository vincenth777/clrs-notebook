import random

from clrs_test_utils import load_solution

radix_sort = load_solution(__file__, "radix_sort").radix_sort


def test_basic():
    assert radix_sort([329, 457, 657, 839, 436, 720, 355]) == [
        329,
        355,
        436,
        457,
        657,
        720,
        839,
    ]


def test_edge():
    assert radix_sort([]) == []
    assert radix_sort([0, 0, 0]) == [0, 0, 0]


def test_other_base():
    data = [5, 1, 9, 3, 7, 2]
    assert radix_sort(list(data), base=2) == sorted(data)


def test_random():
    rng = random.Random(7)
    for _ in range(200):
        data = [rng.randint(0, 100000) for _ in range(rng.randint(0, 40))]
        assert radix_sort(list(data)) == sorted(data)
