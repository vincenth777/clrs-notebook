# Maximum Bipartite Matching

CLRS Chapter 24 (26 in 3rd ed.). A classic application of maximum flow; here you
implement the augmenting-path method directly.

## Task

Implement `max_bipartite_matching(adj, n_left, n_right)` in
`bipartite_matching.py`. Left vertices are `0..n_left-1`, right vertices are
`0..n_right-1`. `adj` is a dict mapping each left vertex to a list of adjacent
right vertices. Return the **size** of a maximum matching.

Use Kuhn's algorithm: for each left vertex, try to find an augmenting path that
frees up a right vertex.

```python
def max_bipartite_matching(adj: dict, n_left: int, n_right: int) -> int: ...
```

## Complexity target

- Time: `O(V * E)`.
