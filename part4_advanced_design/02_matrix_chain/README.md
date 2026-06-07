# Matrix-Chain Multiplication (Dynamic Programming)

CLRS Chapter 14 (15 in 3rd ed.). Find the cheapest way to parenthesize a chain
of matrix products.

## Task

Implement `matrix_chain_order(dims)` in `matrix_chain.py`. `dims` has length
`n + 1`; matrix `A_i` has dimensions `dims[i-1] x dims[i]` for `i = 1..n`.
Return the **minimum number of scalar multiplications** needed to compute the
product `A_1 · A_2 · ... · A_n`.

```python
def matrix_chain_order(dims: list[int]) -> int: ...
```

## Constraints

- For a single matrix (`len(dims) == 2`) the answer is `0`.

## Complexity target

- Time: `O(n^3)`. Space: `O(n^2)`.
