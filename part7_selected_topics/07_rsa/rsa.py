"""RSA, teaching implementation (CLRS Ch. 31)."""


def generate_keypair(p, q, e=65537):
    """Return ((e, n), (d, n)) for distinct primes p, q."""
    raise NotImplementedError("Implement generate_keypair")


def encrypt(m, public_key):
    """Return the ciphertext m^e mod n."""
    raise NotImplementedError("Implement encrypt")


def decrypt(c, private_key):
    """Return the plaintext c^d mod n."""
    raise NotImplementedError("Implement decrypt")
