# Modular Exponentiation

CLRS Chapter 31. Compute `base^exp mod m` efficiently by repeated squaring.

## Task

Implement `mod_exp(base, exp, m)` in `modular_exponentiation.py`. `exp >= 0`,
`m >= 1`. Return `(base ** exp) % m` using the binary (square-and-multiply)
method — do **not** materialize `base ** exp`.

```python
def mod_exp(base: int, exp: int, m: int) -> int: ...
```

## Complexity target

- Time: `O(log exp)` multiplications.
