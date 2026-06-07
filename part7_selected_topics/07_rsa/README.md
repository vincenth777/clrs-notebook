# RSA (Teaching Implementation)

CLRS Chapter 31. The public-key cryptosystem built on modular exponentiation.

> Educational only — a real RSA needs large random primes, secure padding
> (OAEP), and constant-time operations. Don't use this to protect anything.

## Task

In `rsa.py` implement:
- `generate_keypair(p, q, e=65537)` — given two distinct primes, return
  `((e, n), (d, n))` (public key, private key), where `n = p*q`,
  `phi = (p-1)*(q-1)`, `e` is coprime to `phi` (bump it upward if not), and
  `d` is the modular inverse of `e` mod `phi`.
- `encrypt(m, public_key)` — return `m^e mod n` (`0 <= m < n`).
- `decrypt(c, private_key)` — return `c^d mod n`.

```python
def generate_keypair(p, q, e=65537): ...
def encrypt(m, public_key): ...
def decrypt(c, private_key): ...
```

## Complexity target

- `encrypt`/`decrypt`: `O(log exp)` modular multiplications.
