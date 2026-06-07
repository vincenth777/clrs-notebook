import random

from clrs_test_utils import load_solution

fa_search = load_solution(__file__, "finite_automaton_matcher").fa_search


def brute(text, pattern):
    m = len(pattern)
    return [i for i in range(len(text) - m + 1) if text[i : i + m] == pattern]


def test_basic():
    assert fa_search("abababca", "aba") == [0, 2]
    assert fa_search("aaaa", "aa") == [0, 1, 2]
    assert fa_search("abc", "d") == []
    assert fa_search("abc", "") == [0, 1, 2, 3]


def test_random():
    rng = random.Random(58)
    for _ in range(400):
        text = "".join(rng.choice("abc") for _ in range(rng.randint(1, 30)))
        pattern = "".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
        assert fa_search(text, pattern) == brute(text, pattern)
