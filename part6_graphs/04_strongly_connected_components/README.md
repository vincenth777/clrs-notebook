# Strongly Connected Components

CLRS Chapter 20 (22 in 3rd ed.). Two vertices are in the same SCC iff each can
reach the other.

## Task

Implement `strongly_connected_components(graph)` in
`strongly_connected_components.py`. `graph` is a directed adjacency dict
`{u: [v, ...]}` with every vertex as a key. Return the SCCs as a list of
`frozenset`s (any order). Use Kosaraju's two-pass DFS or Tarjan's algorithm.

```python
def strongly_connected_components(graph: dict) -> list[frozenset]: ...
```

## Complexity target

- Time: `O(V + E)`.
