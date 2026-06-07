"""Reference solution: randomized select."""

import random


def _partition(a, lo, hi):
    p = random.randint(lo, hi)
    a[p], a[hi] = a[hi], a[p]
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return i + 1


def randomized_select(a, i):
    if not 1 <= i <= len(a):
        raise IndexError("i out of range")
    b = list(a)
    lo, hi = 0, len(b) - 1
    target = i - 1  # convert to 0-indexed rank
    while True:
        if lo == hi:
            return b[lo]
        q = _partition(b, lo, hi)
        if q == target:
            return b[q]
        elif target < q:
            hi = q - 1
        else:
            lo = q + 1
