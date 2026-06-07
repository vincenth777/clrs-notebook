import random

from clrs_test_utils import load_solution

mod_exp = load_solution(__file__, "modular_exponentiation").mod_exp


def test_known():
    assert mod_exp(7, 256, 13) == pow(7, 256, 13)
    assert mod_exp(2, 0, 5) == 1
    assert mod_exp(0, 0, 1) == 0
    assert mod_exp(5, 3, 1) == 0


def test_random():
    rng = random.Random(52)
    for _ in range(2000):
        base = rng.randint(0, 10**6)
        exp = rng.randint(0, 10**4)
        m = rng.randint(1, 10**6)
        assert mod_exp(base, exp, m) == pow(base, exp, m)
