# Fibonacci Heap

CLRS Chapter 19. A mergeable min-heap with `O(1)` amortized `insert` and
`decrease_key`, and `O(log n)` amortized `extract_min`.

## Task

In `fibonacci_heap.py` implement `FibonacciHeap` (a min-priority queue):
- `insert(key) -> node` — return a handle you can later pass to `decrease_key`.
- `minimum() -> key` — raise `IndexError` if empty.
- `extract_min() -> key` — remove and return the smallest key.
- `decrease_key(node, new_key)` — lower a node's key (raise `ValueError` if
  `new_key` is larger than the current key).
- `is_empty() -> bool`
- `__len__()`

Implement the real structure: a circular doubly linked root list, lazy
insertion, consolidation on `extract_min`, and the cut/cascading-cut for
`decrease_key`.

## Complexity target

- `insert`, `decrease_key`, `minimum`: `O(1)` amortized.
- `extract_min`: `O(log n)` amortized.
