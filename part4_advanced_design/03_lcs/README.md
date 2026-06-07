# Longest Common Subsequence (Dynamic Programming)

CLRS Chapter 14 (15 in 3rd ed.).

## Task

Implement `lcs(x, y)` in `lcs.py`. `x` and `y` are strings. Return **a** longest
common subsequence as a string. (A subsequence keeps relative order but need not
be contiguous.)

```python
def lcs(x: str, y: str) -> str: ...
```

If several LCSs have the same length, any one is accepted; the tests check that
your result is a subsequence of both inputs and has the maximum possible length.

## Complexity target

- Time: `O(len(x) * len(y))`. Space: `O(len(x) * len(y))`.
