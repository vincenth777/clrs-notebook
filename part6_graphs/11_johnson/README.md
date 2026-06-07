# Johnson's Algorithm

CLRS Chapter 23 (25 in 3rd ed.). All-pairs shortest paths for **sparse** graphs
with possibly negative edges: reweight with Bellman-Ford so all weights become
non-negative, then run Dijkstra from every vertex.

## Task

Implement `johnson(n, edges)` in `johnson.py`. Vertices are `0..n-1`. `edges` is a
list of directed weighted edges `(u, v, w)`. Return an `n x n` matrix of
all-pairs shortest distances (`float("inf")` if unreachable, `0` on the
diagonal). If a negative-weight cycle exists, return `None`.

```python
def johnson(n: int, edges: list[tuple[int, int, float]]) -> list[list[float]] | None: ...
```

## Complexity target

- Time: `O(V * E + V^2 log V)`.
