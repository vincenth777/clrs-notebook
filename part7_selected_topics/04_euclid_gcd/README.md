# Euclid's GCD (and Extended Euclid)

CLRS Chapter 31.

## Task

In `euclid_gcd.py` implement:
- `gcd(a, b)` — greatest common divisor (`a, b >= 0`, not both zero).
- `extended_gcd(a, b)` — return `(g, x, y)` such that `a*x + b*y == g == gcd(a, b)`.

```python
def gcd(a: int, b: int) -> int: ...
def extended_gcd(a: int, b: int) -> tuple[int, int, int]: ...
```

## Complexity target

- Time: `O(log(min(a, b)))`.
