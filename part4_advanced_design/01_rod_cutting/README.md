# Rod Cutting (Dynamic Programming)

CLRS Chapter 14 (15 in 3rd ed.). The introductory DP problem.

## Task

Implement `cut_rod(prices, n)` in `rod_cutting.py`. `prices[i]` is the price of a
rod piece of length `i + 1` (so `prices[0]` is the price of length 1).
`len(prices) >= n`. Return the **maximum revenue** obtainable by cutting a rod of
length `n` into integer-length pieces.

```python
def cut_rod(prices: list[int], n: int) -> int: ...
```

Use bottom-up DP (or memoization), not exponential recursion.

## Complexity target

- Time: `O(n^2)`. Space: `O(n)`.
