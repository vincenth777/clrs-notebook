# Miller-Rabin Primality Test

CLRS Chapter 31. A fast (randomized/witness-based) primality test.

## Task

Implement `is_prime(n)` in `miller_rabin.py`. Return `True` if `n` is prime,
`False` otherwise, using the Miller-Rabin test. Using the fixed witness set
`[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]` makes the test deterministic for
all `n < 3.3 * 10^24`, which is more than enough here.

```python
def is_prime(n: int) -> bool: ...
```

Handle `n < 2`, small primes, and even numbers.

## Complexity target

- Time: `O(k log^3 n)` for `k` witnesses.
