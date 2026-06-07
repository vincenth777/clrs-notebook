"""Reference solution: finite-automaton matcher."""


def _build_delta(pattern, alphabet):
    m = len(pattern)
    delta = [dict() for _ in range(m + 1)]
    for q in range(m + 1):
        for c in alphabet:
            k = min(m, q + 1)
            suffix = pattern[:q] + c
            while not suffix.endswith(pattern[:k]):
                k -= 1
            delta[q][c] = k
    return delta


def fa_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    alphabet = set(text) | set(pattern)
    delta = _build_delta(pattern, alphabet)
    result = []
    state = 0
    for i, c in enumerate(text):
        state = delta[state].get(c, 0)
        if state == m:
            result.append(i - m + 1)
    return result
