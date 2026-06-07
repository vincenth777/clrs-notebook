# Counting Sort

CLRS Chapter 8. A stable, non-comparison sort for small integer keys.

## Task

Implement `counting_sort(a, k=None)` in `counting_sort.py`. `a` is a list of
integers in the range `0..k`. Return a **new** sorted list. If `k` is `None`,
infer it as `max(a)`. Must be **stable**.

```python
def counting_sort(a: list[int], k: int | None = None) -> list[int]: ...
```

## Constraints

- All elements satisfy `0 <= x <= k`.
- `a` may be empty.

## Complexity target

- Time: `O(n + k)`. Space: `O(n + k)`.
