import math
import random

from clrs_test_utils import load_solution

mod = load_solution(__file__, "euclid_gcd")
gcd = mod.gcd
extended_gcd = mod.extended_gcd


def test_gcd_known():
    assert gcd(48, 18) == 6
    assert gcd(17, 5) == 1
    assert gcd(0, 7) == 7
    assert gcd(7, 0) == 7


def test_gcd_random():
    rng = random.Random(50)
    for _ in range(1000):
        a = rng.randint(0, 10000)
        b = rng.randint(0, 10000)
        if a == 0 and b == 0:
            continue
        assert gcd(a, b) == math.gcd(a, b)


def test_extended():
    rng = random.Random(51)
    for _ in range(1000):
        a = rng.randint(0, 10000)
        b = rng.randint(0, 10000)
        if a == 0 and b == 0:
            continue
        g, x, y = extended_gcd(a, b)
        assert g == math.gcd(a, b)
        assert a * x + b * y == g
