# Maximum Flow — Ford-Fulkerson / Edmonds-Karp

CLRS Chapter 24 (26 in 3rd ed.).

## Task

Implement `max_flow(n, edges, source, sink)` in `max_flow.py`. Vertices are
`0..n-1`. `edges` is a list of directed capacity edges `(u, v, capacity)` with
non-negative integer capacities (parallel edges add up). Return the value of a
maximum flow from `source` to `sink`.

Use the Edmonds-Karp strategy: repeatedly find an augmenting path with BFS in the
**residual network** and push flow along it.

```python
def max_flow(n, edges, source, sink) -> int: ...
```

## Complexity target

- Time: `O(V * E^2)` (Edmonds-Karp).
