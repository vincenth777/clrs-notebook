# Insertion Sort

CLRS Chapter 2. The classic first algorithm, used to introduce loop invariants.

## Task

Implement `insertion_sort(a)` in `insertion_sort.py`.

- Sort the list `a` into ascending order **in place** and return it.
- Use the insertion-sort method (grow a sorted prefix, insert each new element
  into place by shifting larger elements right).

```python
def insertion_sort(a: list[int]) -> list[int]: ...
```

## Constraints

- `a` may be empty, have one element, duplicates, or negatives.
- Must be a stable, comparison-based sort.

## Complexity target

- Time: `O(n^2)` worst case, `O(n)` on already-sorted input.
- Space: `O(1)` auxiliary.

## Loop invariant (the lesson)

At the start of each iteration of the main loop, the subarray `a[0..j-1]`
consists of the original elements of `a[0..j-1]` but in sorted order.
