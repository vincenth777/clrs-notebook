import random

from clrs_test_utils import load_solution

rabin_karp = load_solution(__file__, "rabin_karp").rabin_karp


def brute(text, pattern):
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i : i + m] == pattern]


def test_basic():
    assert rabin_karp("abababca", "aba") == [0, 2]
    assert rabin_karp("aaaa", "aa") == [0, 1, 2]
    assert rabin_karp("abc", "d") == []
    assert rabin_karp("abc", "") == [0, 1, 2, 3]


def test_random():
    rng = random.Random(56)
    for _ in range(500):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(0, 30)))
        pattern = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
        assert rabin_karp(text, pattern) == brute(text, pattern)
