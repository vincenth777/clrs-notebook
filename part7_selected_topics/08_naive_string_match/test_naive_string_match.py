import random

from clrs_test_utils import load_solution

naive_search = load_solution(__file__, "naive_string_match").naive_search


def brute(text, pattern):
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i : i + m] == pattern]


def test_basic():
    assert naive_search("abababca", "aba") == [0, 2]
    assert naive_search("aaaa", "aa") == [0, 1, 2]
    assert naive_search("abc", "d") == []


def test_empty_pattern():
    assert naive_search("abc", "") == [0, 1, 2, 3]


def test_random():
    rng = random.Random(55)
    for _ in range(500):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 20)))
        pattern = "".join(rng.choice("ab") for _ in range(rng.randint(0, 4)))
        assert naive_search(text, pattern) == brute(text, pattern)
