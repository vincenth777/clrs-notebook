# Approximate Vertex Cover (2-approximation)

CLRS Chapter 35.

## Task

Implement `approx_vertex_cover(n, edges)` in `vertex_cover_approx.py`. Vertices
are `0..n-1`. `edges` is a list of undirected edges `(u, v)`. Return a vertex
cover (a set of vertices touching every edge) whose size is at most twice the
optimum.

Algorithm: while there is an uncovered edge `(u, v)`, add **both** `u` and `v`
to the cover and remove all edges incident to either.

```python
def approx_vertex_cover(n: int, edges: list[tuple[int, int]]) -> set: ...
```

## Complexity target

- Time: `O(V + E)`. Approximation ratio: `2`.
