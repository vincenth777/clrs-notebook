# Fast Fourier Transform

CLRS Chapter 30. The recursive Cooley-Tukey FFT computes the discrete Fourier
transform in `O(n log n)`.

## Task

Implement `fft(a)` in `fft.py`. `a` is a list of numbers (real or complex) whose
length `n` is a power of two. Return the DFT as a list of `n` complex numbers,
where

`X[k] = sum_{j=0}^{n-1} a[j] * exp(-2*pi*i*j*k / n)`.

Use divide-and-conquer (split into even/odd indices and combine with twiddle
factors), not the `O(n^2)` definition.

```python
def fft(a: list[complex]) -> list[complex]: ...
```

## Complexity target

- Time: `O(n log n)`.
