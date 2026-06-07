import random

from clrs_test_utils import load_solution

mod = load_solution(__file__, "rsa")
generate_keypair = mod.generate_keypair
encrypt = mod.encrypt
decrypt = mod.decrypt


def test_roundtrip_small():
    pub, priv = generate_keypair(61, 53, e=17)
    n = pub[1]
    for m in range(0, min(n, 200)):
        assert decrypt(encrypt(m, pub), priv) == m


def test_default_e_bumped_when_needed():
    # phi shares a factor with default e in some cases; keys must still work.
    pub, priv = generate_keypair(11, 23)
    n = pub[1]
    for m in [0, 1, 2, 100, n - 1]:
        assert decrypt(encrypt(m, pub), priv) == m


def test_roundtrip_random():
    rng = random.Random(54)
    primes = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149]
    for _ in range(50):
        p, q = rng.sample(primes, 2)
        pub, priv = generate_keypair(p, q, e=rng.choice([3, 5, 17, 257]))
        n = pub[1]
        for _ in range(20):
            m = rng.randrange(n)
            assert decrypt(encrypt(m, pub), priv) == m
