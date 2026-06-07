"""Reference solution: bucket sort for floats in [0, 1)."""


def _insertion_sort(b):
    for j in range(1, len(b)):
        key = b[j]
        i = j - 1
        while i >= 0 and b[i] > key:
            b[i + 1] = b[i]
            i -= 1
        b[i + 1] = key
    return b


def bucket_sort(a):
    n = len(a)
    if n == 0:
        return []
    buckets = [[] for _ in range(n)]
    for x in a:
        idx = int(n * x)
        if idx == n:  # guard for x extremely close to 1.0
            idx = n - 1
        buckets[idx].append(x)
    result = []
    for b in buckets:
        result.extend(_insertion_sort(b))
    return result
