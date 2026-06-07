"""Reference solution: subset-sum FPTAS via trimming."""


def _merge(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        elif a[i] > b[j]:
            result.append(b[j])
            j += 1
        else:
            result.append(a[i])
            i += 1
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def _trim(values, delta):
    if not values:
        return values
    trimmed = [values[0]]
    last = values[0]
    for y in values[1:]:
        if y > last * (1 + delta):
            trimmed.append(y)
            last = y
    return trimmed


def approx_subset_sum(nums, target, eps):
    n = len(nums)
    reachable = [0]
    delta = eps / (2 * n) if n > 0 else 0
    for x in nums:
        reachable = _merge(reachable, [y + x for y in reachable])
        reachable = _trim(reachable, delta)
        reachable = [y for y in reachable if y <= target]
    return max(reachable)
