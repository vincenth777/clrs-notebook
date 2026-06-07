# Huffman Coding (Greedy)

CLRS Chapter 15 (16 in 3rd ed.). Build an optimal prefix-free binary code.

## Task

Implement `huffman(freqs)` in `huffman.py`. `freqs` is a dict mapping each symbol
to a positive frequency/weight. Return a dict mapping each symbol to its binary
code string (e.g. `"0"`, `"10"`, `"110"`).

Build the code greedily: repeatedly merge the two lowest-frequency nodes with a
min-priority queue, then assign `0`/`1` along the tree edges.

```python
def huffman(freqs: dict) -> dict: ...
```

## Constraints

- Empty input returns `{}`.
- A single symbol gets the code `"0"`.
- Codes must be **prefix-free** and minimize total weighted length
  `sum(freq[s] * len(code[s]))`. Many optimal codings exist; the tests check
  prefix-freeness and that the total weighted length is optimal.

## Complexity target

- Time: `O(n log n)`.
