# Convex Hull

CLRS Chapter 33. Compute the smallest convex polygon enclosing a set of points.

## Task

Implement `convex_hull(points)` in `convex_hull.py`. `points` is a list of
`(x, y)` tuples. Return the vertices of the convex hull in **counterclockwise**
order, starting anywhere, with no repeated first/last point. Exclude points that
lie *on* a hull edge (only true corners). You may use the Graham scan or Andrew's
monotone chain.

```python
def convex_hull(points: list[tuple[float, float]]) -> list[tuple[float, float]]: ...
```

## Constraints

- Assume at least 3 non-collinear points for the interesting case.

## Complexity target

- Time: `O(n log n)`.
