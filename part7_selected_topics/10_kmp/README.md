# Knuth-Morris-Pratt (KMP)

CLRS Chapter 32. Linear-time string matching using the prefix function to skip
re-examination after a mismatch.

## Task

Implement `kmp_search(text, pattern)` in `kmp.py`. Return all 0-based start
indices where `pattern` occurs in `text`, in increasing order. Build the prefix
(failure) function and use it to avoid backtracking in `text`. An empty pattern
matches at every position.

```python
def kmp_search(text: str, pattern: str) -> list[int]: ...
```

## Complexity target

- Time: `O(n + m)`.
