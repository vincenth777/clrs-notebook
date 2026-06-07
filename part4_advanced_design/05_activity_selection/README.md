# Activity Selection (Greedy)

CLRS Chapter 15 (16 in 3rd ed.). Pick the largest set of mutually compatible
activities.

## Task

Implement `activity_selection(activities)` in `activity_selection.py`.
`activities` is a list of `(start, finish)` pairs. Return a **maximum-size**
list of activities that don't overlap (one may finish exactly when the next
starts). Use the greedy "earliest finishing time" rule.

```python
def activity_selection(activities: list[tuple[int, int]]) -> list[tuple[int, int]]: ...
```

If multiple optimal sets exist, any one is accepted; the tests check that the
result is conflict-free and has the maximum possible size.

## Complexity target

- Time: `O(n log n)` (dominated by sorting).
