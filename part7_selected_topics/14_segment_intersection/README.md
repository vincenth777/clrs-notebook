# Segment Intersection

CLRS Chapter 33. The orientation-based predicate for whether two line segments
intersect.

## Task

Implement `segments_intersect(p1, p2, p3, p4)` in `segment_intersection.py`. Each
argument is an `(x, y)` point. Return `True` if segment `p1p2` intersects segment
`p3p4` (including touching at an endpoint and collinear overlap), else `False`.

Use the cross-product `direction` test plus an `on_segment` check for the
collinear/boundary cases — avoid floating-point division.

```python
def segments_intersect(p1, p2, p3, p4) -> bool: ...
```

## Complexity target

- Time: `O(1)`.
