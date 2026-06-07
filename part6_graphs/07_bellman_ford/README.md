# Bellman-Ford

CLRS Chapter 22 (24 in 3rd ed.). Single-source shortest paths that handle
**negative edge weights** and detect negative-weight cycles.

## Task

Implement `bellman_ford(n, edges, source)` in `bellman_ford.py`. Vertices are
`0..n-1`. `edges` is a list of **directed** weighted edges `(u, v, w)`. Return a
dict `{v: distance}` for all vertices (`float("inf")` if unreachable). If a
negative-weight cycle is reachable from `source`, return `None`.

```python
def bellman_ford(n, edges, source) -> dict | None: ...
```

## Complexity target

- Time: `O(V * E)`.
