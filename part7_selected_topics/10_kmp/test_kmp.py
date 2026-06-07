import random

from clrs_test_utils import load_solution

kmp_search = load_solution(__file__, "kmp").kmp_search


def brute(text, pattern):
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i : i + m] == pattern]


def test_basic():
    assert kmp_search("abababca", "aba") == [0, 2]
    assert kmp_search("aaaa", "aa") == [0, 1, 2]
    assert kmp_search("abc", "d") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]


def test_random():
    rng = random.Random(57)
    for _ in range(500):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 30)))
        pattern = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
        assert kmp_search(text, pattern) == brute(text, pattern)
