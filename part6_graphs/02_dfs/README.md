# Depth-First Search

CLRS Chapter 20 (22 in 3rd ed.).

## Task

Implement `dfs(graph)` in `dfs.py`. `graph` is an adjacency dict `{u: [v, ...]}`
where **every vertex appears as a key** (use `[]` for no out-edges). Run a full
DFS over the whole graph and return a dict mapping each vertex to a
`(discovery_time, finish_time)` tuple.

Use a global clock that starts at `1` and increments on every discovery and
every finish, so the `2 * V` timestamps are exactly `1..2V`. For determinism,
start DFS from vertices in sorted order and visit neighbors in adjacency-list
order.

```python
def dfs(graph: dict) -> dict: ...
```

## Complexity target

- Time: `O(V + E)`.
