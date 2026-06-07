"""Reference solution: recursive Cooley-Tukey FFT."""

import cmath


def fft(a):
    n = len(a)
    if n == 1:
        return [complex(a[0])]
    even = fft(a[0::2])
    odd = fft(a[1::2])
    result = [0] * n
    for k in range(n // 2):
        twiddle = cmath.exp(-2j * cmath.pi * k / n) * odd[k]
        result[k] = even[k] + twiddle
        result[k + n // 2] = even[k] - twiddle
    return result
