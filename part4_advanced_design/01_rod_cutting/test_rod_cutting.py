import random

from clrs_test_utils import load_solution

cut_rod = load_solution(__file__, "rod_cutting").cut_rod


def brute(prices, n):
    if n == 0:
        return 0
    return max(prices[i - 1] + brute(prices, n - i) for i in range(1, n + 1))


def test_clrs_example():
    prices = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]
    assert cut_rod(prices, 4) == 10
    assert cut_rod(prices, 7) == 18
    assert cut_rod(prices, 10) == 30


def test_zero():
    assert cut_rod([2, 3, 4], 0) == 0


def test_random():
    rng = random.Random(17)
    for _ in range(200):
        n = rng.randint(0, 12)
        prices = [rng.randint(1, 20) for _ in range(max(n, 1))]
        assert cut_rod(prices, n) == brute(prices, n)
