# Approximate TSP (2-approximation, metric)

CLRS Chapter 35. For a complete graph whose distances satisfy the triangle
inequality, a preorder walk of an MST is at most twice the optimal tour.

## Task

Implement `approx_tsp_tour(n, dist)` in `tsp_approx.py`. Vertices are `0..n-1`.
`dist` is an `n x n` symmetric distance matrix obeying the triangle inequality.
Return a tour as a list of all `n` vertices (a permutation) — the order in which
to visit them, returning to the start implicitly. Build an MST, then return the
vertices in the order first visited by a preorder DFS from vertex `0`.

```python
def approx_tsp_tour(n: int, dist: list[list[float]]) -> list[int]: ...
```

## Complexity target

- Time: `O(V^2)`. Approximation ratio: `2`.
