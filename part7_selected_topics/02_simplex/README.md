# Simplex (Linear Programming)

CLRS Chapter 29. Solve a linear program in standard form.

## Task

Implement `simplex(c, A, b)` in `simplex.py`. Solve:

```
maximize    c · x
subject to  A x <= b
            x >= 0
```

with `b >= 0` (so the origin is a feasible starting basis). `c` has length `n`,
`A` is `m x n`, `b` has length `m`. Return a tuple `(optimal_value, x)` where `x`
is the optimal decision vector (length `n`). If the LP is unbounded, raise
`ValueError`.

Use the simplex tableau with **Bland's rule** (smallest-index entering/leaving)
to guarantee termination.

```python
def simplex(c, A, b) -> tuple[float, list[float]]: ...
```

## Complexity target

- Exponential worst case; efficient in practice.
