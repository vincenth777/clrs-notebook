import random
from functools import lru_cache

from clrs_test_utils import load_solution

lcs = load_solution(__file__, "lcs").lcs


def lcs_length(x, y):
    @lru_cache(None)
    def f(i, j):
        if i == 0 or j == 0:
            return 0
        if x[i - 1] == y[j - 1]:
            return 1 + f(i - 1, j - 1)
        return max(f(i - 1, j), f(i, j - 1))

    return f(len(x), len(y))


def is_subsequence(s, t):
    it = iter(t)
    return all(ch in it for ch in s)


def check(x, y):
    result = lcs(x, y)
    assert is_subsequence(result, x)
    assert is_subsequence(result, y)
    assert len(result) == lcs_length(x, y)


def test_classic():
    check("ABCBDAB", "BDCABA")  # length 4
    check("AGGTAB", "GXTXAYB")  # "GTAB"


def test_empty():
    assert lcs("", "abc") == ""
    assert lcs("abc", "") == ""


def test_random():
    rng = random.Random(19)
    alphabet = "ABC"
    for _ in range(300):
        x = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 9)))
        y = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 9)))
        check(x, y)
