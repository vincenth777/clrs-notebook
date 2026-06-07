"""Reference solution: RSA (teaching only)."""


def _extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _extended_gcd(b, a % b)
    return g, y, x - (a // b) * y


def _mod_inverse(a, m):
    g, x, _ = _extended_gcd(a % m, m)
    if g != 1:
        raise ValueError("no modular inverse")
    return x % m


def generate_keypair(p, q, e=65537):
    if p == q:
        raise ValueError("p and q must be distinct")
    n = p * q
    phi = (p - 1) * (q - 1)
    g = _extended_gcd(e, phi)[0]
    while g != 1:
        e += 1
        g = _extended_gcd(e, phi)[0]
    d = _mod_inverse(e, phi)
    return (e, n), (d, n)


def encrypt(m, public_key):
    e, n = public_key
    return pow(m, e, n)


def decrypt(c, private_key):
    d, n = private_key
    return pow(c, d, n)
