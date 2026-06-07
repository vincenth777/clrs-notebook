import random

from clrs_test_utils import load_solution

bucket_sort = load_solution(__file__, "bucket_sort").bucket_sort


def test_basic():
    data = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68]
    assert bucket_sort(list(data)) == sorted(data)


def test_empty():
    assert bucket_sort([]) == []


def test_random():
    rng = random.Random(8)
    for _ in range(200):
        data = [rng.random() for _ in range(rng.randint(0, 60))]
        assert bucket_sort(list(data)) == sorted(data)
