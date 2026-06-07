import random

from clrs_test_utils import load_solution

find_maximum_subarray = load_solution(__file__, "maximum_subarray").find_maximum_subarray


def brute_force_max(a):
    n = len(a)
    best = None
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += a[j]
            if best is None or s > best:
                best = s
    return best


def check(a):
    low, high, total = find_maximum_subarray(a)
    assert 0 <= low <= high < len(a)
    assert sum(a[low : high + 1]) == total
    assert total == brute_force_max(a)


def test_single():
    check([5])
    check([-5])


def test_classic_clrs_example():
    a = [13, -3, -25, 20, -3, -16, -23, 18, 20, -7, 12, -5, -22, 15, -4, 7]
    check(a)


def test_all_negative():
    check([-8, -3, -6, -2, -5, -4])


def test_all_positive():
    check([1, 2, 3, 4])


def test_random():
    rng = random.Random(2)
    for _ in range(300):
        a = [rng.randint(-20, 20) for _ in range(rng.randint(1, 25))]
        check(a)
