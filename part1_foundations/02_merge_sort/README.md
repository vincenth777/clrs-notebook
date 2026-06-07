# Merge Sort

CLRS Chapter 2. Introduces divide-and-conquer and recurrences (`T(n) = 2T(n/2) + O(n)`).

## Task

Implement `merge_sort(a)` in `merge_sort.py`. Return a **new** ascending-sorted
list. Internally, recursively split, sort each half, and `merge` the two sorted
halves in linear time.

```python
def merge_sort(a: list[int]) -> list[int]: ...
```

## Constraints

- Must be stable.
- Don't just call `sorted()` — implement the merge.

## Complexity target

- Time: `O(n log n)` in all cases.
- Space: `O(n)` auxiliary.
