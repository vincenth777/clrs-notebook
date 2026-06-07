# Dijkstra's Algorithm

CLRS Chapter 22 (24 in 3rd ed.). Single-source shortest paths for graphs with
**non-negative** edge weights.

## Task

Implement `dijkstra(graph, source)` in `dijkstra.py`. `graph` is a weighted
adjacency dict `{u: [(v, w), ...]}` with non-negative weights and every vertex as
a key. Return a dict `{v: distance}` for all vertices (`float("inf")` if
unreachable). Use a min-priority queue.

```python
def dijkstra(graph: dict, source) -> dict: ...
```

## Complexity target

- Time: `O((V + E) log V)` with a binary heap.
