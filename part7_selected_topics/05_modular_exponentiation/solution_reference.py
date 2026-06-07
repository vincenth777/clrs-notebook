"""Reference solution: modular exponentiation."""


def mod_exp(base, exp, m):
    result = 1 % m
    base %= m
    while exp > 0:
        if exp & 1:
            result = (result * base) % m
        base = (base * base) % m
        exp >>= 1
    return result
