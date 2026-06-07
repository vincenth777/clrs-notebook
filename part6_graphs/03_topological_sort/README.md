# Topological Sort

CLRS Chapter 20 (22 in 3rd ed.).

## Task

Implement `topological_sort(graph)` in `topological_sort.py`. `graph` is a DAG as
an adjacency dict `{u: [v, ...]}` with every vertex present as a key. Return a
list of all vertices in a valid topological order (for every edge `u -> v`, `u`
appears before `v`).

```python
def topological_sort(graph: dict) -> list: ...
```

Any valid order is accepted. (You may assume the graph is acyclic.)

## Complexity target

- Time: `O(V + E)`.
