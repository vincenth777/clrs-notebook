# LU Decomposition

CLRS Chapter 28. Factor a square matrix `A = L * U` into a unit lower-triangular
`L` and an upper-triangular `U` (Gaussian elimination without pivoting).

## Task

Implement `lu_decomposition(A)` in `lu_decomposition.py`. `A` is an `n x n` matrix
(list of lists of numbers) with non-zero pivots. Return `(L, U)` where `L` is
unit lower-triangular (1s on the diagonal) and `U` is upper-triangular, and
`L @ U == A`.

```python
def lu_decomposition(A) -> tuple[list[list[float]], list[list[float]]]: ...
```

## Constraints

- Assume no zero pivot arises (the tests use diagonally dominant matrices).

## Complexity target

- Time: `O(n^3)`.
