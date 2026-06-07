"""Reference solution: maximum subarray (Kadane, O(n))."""


def find_maximum_subarray(a):
    if not a:
        raise ValueError("array must be non-empty")
    best_sum = cur_sum = a[0]
    best_low = best_high = 0
    cur_low = 0
    for i in range(1, len(a)):
        if cur_sum < 0:
            cur_sum = a[i]
            cur_low = i
        else:
            cur_sum += a[i]
        if cur_sum > best_sum:
            best_sum = cur_sum
            best_low = cur_low
            best_high = i
    return best_low, best_high, best_sum
