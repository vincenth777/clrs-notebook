"""Reference solution: LSD radix sort."""


def _counting_sort_by_digit(a, exp, base):
    output = [0] * len(a)
    counts = [0] * base
    for x in a:
        counts[(x // exp) % base] += 1
    for i in range(1, base):
        counts[i] += counts[i - 1]
    for x in reversed(a):
        d = (x // exp) % base
        counts[d] -= 1
        output[counts[d]] = x
    return output


def radix_sort(a, base=10):
    if not a:
        return []
    out = list(a)
    max_val = max(out)
    exp = 1
    while max_val // exp > 0:
        out = _counting_sort_by_digit(out, exp, base)
        exp *= base
    return out
