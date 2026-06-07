# Maximum Subarray

CLRS Chapter 4. A divide-and-conquer warm-up (you may also know Kadane's
linear-time version — either is fine here).

## Task

Implement `find_maximum_subarray(a)` in `maximum_subarray.py`.

Return a tuple `(low, high, total)` where `a[low..high]` (inclusive) is a
**non-empty** contiguous subarray with the maximum possible sum, and `total` is
that sum.

```python
def find_maximum_subarray(a: list[int]) -> tuple[int, int, int]: ...
```

## Constraints

- `a` is non-empty.
- Values may be negative; if all are negative, the answer is the single largest
  element.
- If several subarrays tie for the max sum, any valid one is accepted (the tests
  only check that `total` is optimal and that `sum(a[low:high+1]) == total`).

## Complexity target

- `O(n log n)` (divide and conquer) or `O(n)` (Kadane).
