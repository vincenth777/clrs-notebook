# DAG Shortest Paths

CLRS Chapter 22 (24 in 3rd ed.). On a DAG you can find shortest paths in linear
time by relaxing edges in topological order (weights may be negative).

## Task

Implement `dag_shortest_paths(graph, source)` in `dag_shortest_paths.py`. `graph`
is a weighted DAG as `{u: [(v, w), ...]}` with every vertex as a key. Return a
dict `{v: distance}` for all vertices (`float("inf")` if unreachable).

```python
def dag_shortest_paths(graph: dict, source) -> dict: ...
```

## Complexity target

- Time: `O(V + E)`.
