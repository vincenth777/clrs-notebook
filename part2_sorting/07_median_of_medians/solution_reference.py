"""Reference solution: deterministic median-of-medians select."""


def _select_rank(a, k):
    """Return the element of 0-indexed rank k in list a."""
    if len(a) <= 5:
        return sorted(a)[k]

    medians = []
    for i in range(0, len(a), 5):
        group = sorted(a[i : i + 5])
        medians.append(group[len(group) // 2])

    pivot = _select_rank(medians, len(medians) // 2)

    lows = [x for x in a if x < pivot]
    pivots = [x for x in a if x == pivot]
    highs = [x for x in a if x > pivot]

    if k < len(lows):
        return _select_rank(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return _select_rank(highs, k - len(lows) - len(pivots))


def select(a, i):
    if not 1 <= i <= len(a):
        raise IndexError("i out of range")
    return _select_rank(list(a), i - 1)
