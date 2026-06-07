# Median of Medians (Worst-Case Linear Select)

CLRS Chapter 9. The deterministic `SELECT` that guarantees `O(n)` worst case by
choosing a provably good pivot: the median of group-of-5 medians.

## Task

Implement `select(a, i)` in `median_of_medians.py`. Return the **`i`-th
smallest** element (1-indexed). Use the median-of-medians pivot strategy:

1. Divide elements into groups of 5 and find each group's median.
2. Recursively `select` the median of those medians as the pivot.
3. Partition around it and recurse into the appropriate side.

```python
def select(a: list[int], i: int) -> int: ...
```

## Constraints

- `1 <= i <= len(a)`.

## Complexity target

- Time: `O(n)` worst case.
