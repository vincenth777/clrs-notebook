"""Reference solution: naive string matching."""


def naive_search(text, pattern):
    n, m = len(text), len(pattern)
    result = []
    for s in range(n - m + 1):
        if text[s : s + m] == pattern:
            result.append(s)
    return result
