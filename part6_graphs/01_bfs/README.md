# Breadth-First Search

CLRS Chapter 20 (22 in 3rd ed.).

## Task

Implement `bfs(graph, source)` in `bfs.py`. `graph` is an adjacency dict
`{u: [v, ...]}` (unweighted, directed or undirected). Return a dict mapping each
**reachable** vertex to its shortest-path distance (in edges) from `source`.
`source` itself has distance `0`.

```python
def bfs(graph: dict, source) -> dict: ...
```

Unreachable vertices are simply absent from the result.

## Complexity target

- Time: `O(V + E)`.
