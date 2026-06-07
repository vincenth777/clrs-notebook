# Strassen's Matrix Multiplication

CLRS Chapter 4. Multiply two `n x n` matrices in `O(n^log2(7)) ≈ O(n^2.807)`
using 7 recursive multiplications instead of 8.

## Task

Implement `strassen(A, B)` in `strassen.py`. `A` and `B` are square matrices
(lists of lists) whose dimension `n` is a power of two. Return `A · B`.

```python
def strassen(A: list[list[float]], B: list[list[float]]) -> list[list[float]]: ...
```

You must actually use Strassen's 7-product recursion (`M1..M7`), not the naive
triple loop. Use the naive method only as the base case for `1x1` (or small)
blocks.

## Constraints

- `n` is a power of two (`1, 2, 4, 8, ...`).
- Entries are integers or floats.

## Complexity target

- Time: `O(n^2.807)`.
