# Minimum Spanning Tree — Kruskal

CLRS Chapter 21 (23 in 3rd ed.).

## Task

Implement `kruskal(n, edges)` in `kruskal.py`. Vertices are `0..n-1`. `edges` is a
list of undirected weighted edges `(u, v, w)`. Return the **total weight** of a
minimum spanning tree. Assume the graph is connected.

Build the MST greedily: sort edges by weight and add an edge if it joins two
different components (use union-find).

```python
def kruskal(n: int, edges: list[tuple[int, int, float]]) -> float: ...
```

## Complexity target

- Time: `O(E log E)`.
