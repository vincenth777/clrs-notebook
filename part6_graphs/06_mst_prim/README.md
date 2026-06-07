# Minimum Spanning Tree — Prim

CLRS Chapter 21 (23 in 3rd ed.).

## Task

Implement `prim(n, edges)` in `prim.py`. Vertices are `0..n-1`. `edges` is a list
of undirected weighted edges `(u, v, w)`. Return the **total weight** of a
minimum spanning tree. Assume the graph is connected.

Grow the tree from a start vertex, repeatedly adding the cheapest edge crossing
to a new vertex (use a min-priority queue).

```python
def prim(n: int, edges: list[tuple[int, int, float]]) -> float: ...
```

## Complexity target

- Time: `O(E log V)` with a binary heap.
