import cmath
import random

from clrs_test_utils import load_solution

fft = load_solution(__file__, "fft").fft


def naive_dft(a):
    n = len(a)
    return [
        sum(a[j] * cmath.exp(-2j * cmath.pi * j * k / n) for j in range(n))
        for k in range(n)
    ]


def close(xs, ys):
    return all(abs(x - y) < 1e-6 for x, y in zip(xs, ys))


def test_single():
    assert close(fft([5]), [5])


def test_known():
    assert close(fft([1, 1, 1, 1]), [4, 0, 0, 0])


def test_random_vs_naive():
    rng = random.Random(68)
    for size in (1, 2, 4, 8, 16):
        for _ in range(30):
            a = [complex(rng.uniform(-5, 5), rng.uniform(-5, 5)) for _ in range(size)]
            assert close(fft(a), naive_dft(a))
