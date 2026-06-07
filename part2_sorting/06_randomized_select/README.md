# Randomized Select

CLRS Chapter 9. Find the `i`-th smallest element (an order statistic) in
expected linear time, using quicksort's partition without fully sorting.

## Task

Implement `randomized_select(a, i)` in `randomized_select.py`. Return the
**`i`-th smallest** element of `a`, where `i` is **1-indexed**
(`i = 1` is the minimum, `i = len(a)` is the maximum). You may mutate a copy of
`a`. Use randomized partitioning and recurse into only one side.

```python
def randomized_select(a: list[int], i: int) -> int: ...
```

## Constraints

- `1 <= i <= len(a)`.

## Complexity target

- Time: `O(n)` expected, `O(n^2)` worst case.
