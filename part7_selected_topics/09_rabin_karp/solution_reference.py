"""Reference solution: Rabin-Karp with a rolling hash."""

_BASE = 256
_MOD = 1_000_000_007


def rabin_karp(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []

    high = pow(_BASE, m - 1, _MOD)
    p_hash = 0
    t_hash = 0
    for i in range(m):
        p_hash = (p_hash * _BASE + ord(pattern[i])) % _MOD
        t_hash = (t_hash * _BASE + ord(text[i])) % _MOD

    result = []
    for s in range(n - m + 1):
        if p_hash == t_hash and text[s : s + m] == pattern:
            result.append(s)
        if s < n - m:
            t_hash = (t_hash - ord(text[s]) * high) % _MOD
            t_hash = (t_hash * _BASE + ord(text[s + m])) % _MOD
    return result
