# Radix Sort

CLRS Chapter 8. Sort integers digit by digit (least-significant first) using a
stable counting sort per digit.

## Task

Implement `radix_sort(a, base=10)` in `radix_sort.py`. `a` is a list of
non-negative integers. Return a **new** sorted list. Sort by each digit from
least to most significant, using a stable subroutine.

```python
def radix_sort(a: list[int], base: int = 10) -> list[int]: ...
```

## Constraints

- All elements are `>= 0`.
- `a` may be empty.

## Complexity target

- Time: `O(d * (n + base))` where `d` is the number of digits.
