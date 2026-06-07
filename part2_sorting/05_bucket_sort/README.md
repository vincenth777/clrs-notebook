# Bucket Sort

CLRS Chapter 8. Distribute uniformly-distributed floats in `[0, 1)` into `n`
buckets, sort each bucket, and concatenate.

## Task

Implement `bucket_sort(a)` in `bucket_sort.py`. `a` is a list of floats in
`[0, 1)`. Return a **new** sorted list. Create `n` buckets, place element `x`
into bucket `floor(n * x)`, sort each bucket (e.g. insertion sort), then
concatenate.

```python
def bucket_sort(a: list[float]) -> list[float]: ...
```

## Constraints

- All elements satisfy `0 <= x < 1`.
- `a` may be empty.

## Complexity target

- Time: `O(n)` expected on uniform input, `O(n^2)` worst case.
