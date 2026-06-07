# Subset-Sum FPTAS

CLRS Chapter 35. A fully polynomial-time approximation scheme: find a subset
whose sum is close to (but not exceeding) a target.

## Task

Implement `approx_subset_sum(nums, target, eps)` in `subset_sum_approx.py`.
`nums` is a list of positive integers, `target` a positive integer, and
`0 < eps < 1`. Return the largest subset sum `z` with `z <= target` and
`z >= (1 - eps) * optimal`, where `optimal` is the best achievable subset sum not
exceeding `target`.

Use the trimming method: maintain a sorted list of reachable sums, after each
element trim values that are within a `(1 + eps / (2n))` factor of a kept value,
and drop anything above `target`.

```python
def approx_subset_sum(nums: list[int], target: int, eps: float) -> int: ...
```

## Complexity target

- Time: polynomial in `n` and `1/eps`.
