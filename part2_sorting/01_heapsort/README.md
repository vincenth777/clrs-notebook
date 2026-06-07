# Heapsort

CLRS Chapter 6. Sort using a binary **max-heap** stored in an array.

## Task

Implement `heapsort(a)` in `heapsort.py`. Sort `a` ascending **in place** and
return it. You should build a max-heap, then repeatedly swap the root to the end
and sift down.

```python
def heapsort(a: list[int]) -> list[int]: ...
```

Bonus practice (not tested, but encouraged): write `max_heapify`,
`build_max_heap`, and a `MaxPriorityQueue` with `insert` / `extract_max`.

## Complexity target

- Time: `O(n log n)` worst case.
- Space: `O(1)` auxiliary.
