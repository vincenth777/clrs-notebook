# Rabin-Karp

CLRS Chapter 32. String matching with a rolling hash.

## Task

Implement `rabin_karp(text, pattern)` in `rabin_karp.py`. Return all 0-based start
indices where `pattern` occurs in `text`, in increasing order. Use a rolling hash
to skip most full comparisons; verify candidate matches to avoid false positives
from hash collisions. An empty pattern matches at every position.

```python
def rabin_karp(text: str, pattern: str) -> list[int]: ...
```

## Complexity target

- Time: `O(n + m)` average, `O((n - m + 1) * m)` worst case.
