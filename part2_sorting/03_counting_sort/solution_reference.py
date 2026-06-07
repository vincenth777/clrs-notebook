"""Reference solution: counting sort (stable)."""


def counting_sort(a, k=None):
    if not a:
        return []
    if k is None:
        k = max(a)
    counts = [0] * (k + 1)
    for x in a:
        counts[x] += 1
    for i in range(1, k + 1):
        counts[i] += counts[i - 1]
    output = [0] * len(a)
    for x in reversed(a):
        counts[x] -= 1
        output[counts[x]] = x
    return output
