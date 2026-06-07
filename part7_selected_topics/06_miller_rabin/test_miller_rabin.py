import random

from clrs_test_utils import load_solution

is_prime = load_solution(__file__, "miller_rabin").is_prime


def sieve(limit):
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if is_p[i]:
            for j in range(i * i, limit + 1, i):
                is_p[j] = False
    return is_p


def test_small_numbers_against_sieve():
    limit = 20000
    is_p = sieve(limit)
    for n in range(limit + 1):
        assert is_prime(n) == is_p[n], n


def test_known_large_primes():
    primes = [104729, 1299709, 15485863, 982451653, (1 << 31) - 1]
    for p in primes:
        assert is_prime(p)


def test_known_large_composites():
    composites = [104729 * 104723, 982451653 * 2, (1 << 31) - 3, 561, 41041]
    for c in composites:
        assert not is_prime(c)


def test_random_products_are_composite():
    rng = random.Random(53)
    is_p = sieve(2000)
    primes = [i for i in range(2, 2001) if is_p[i]]
    for _ in range(500):
        a, b = rng.choice(primes), rng.choice(primes)
        assert not is_prime(a * b)
