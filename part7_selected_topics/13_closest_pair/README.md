# Closest Pair of Points

CLRS Chapter 33. Find the smallest distance between any two of `n` points in the
plane.

## Task

Implement `closest_pair(points)` in `closest_pair.py`. `points` is a list of
`(x, y)` tuples (at least 2 points). Return the minimum Euclidean distance
between any two distinct points as a float. Use the `O(n log n)` divide-and-conquer
method (split by x, recurse, then check the middle strip sorted by y).

```python
def closest_pair(points: list[tuple[float, float]]) -> float: ...
```

## Complexity target

- Time: `O(n log n)`.
