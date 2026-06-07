# Quicksort

CLRS Chapter 7. Divide-and-conquer around a pivot via in-place partitioning.

## Task

Implement `quicksort(a)` in `quicksort.py`. Sort `a` ascending **in place** and
return it. Use a partition step (Lomuto or Hoare). Randomizing the pivot is
recommended to avoid the `O(n^2)` worst case on sorted input.

```python
def quicksort(a: list[int]) -> list[int]: ...
```

## Complexity target

- Time: `O(n log n)` expected, `O(n^2)` worst case.
- Space: `O(log n)` expected stack.
