# Floyd-Warshall

CLRS Chapter 23 (25 in 3rd ed.). All-pairs shortest paths via dynamic
programming over intermediate vertices.

## Task

Implement `floyd_warshall(n, edges)` in `floyd_warshall.py`. Vertices are
`0..n-1`. `edges` is a list of **directed** weighted edges `(u, v, w)` (weights
may be negative; assume no negative-weight cycle). Return an `n x n` matrix
`dist` where `dist[i][j]` is the shortest distance from `i` to `j`
(`float("inf")` if unreachable, `0` on the diagonal). If there are parallel
edges, use the minimum weight.

```python
def floyd_warshall(n: int, edges: list[tuple[int, int, float]]) -> list[list[float]]: ...
```

## Complexity target

- Time: `O(V^3)`. Space: `O(V^2)`.
