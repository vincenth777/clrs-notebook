# Naive String Matching

CLRS Chapter 32.

## Task

Implement `naive_search(text, pattern)` in `naive_string_match.py`. Return a list
of all 0-based starting indices where `pattern` occurs in `text` (overlaps
allowed), in increasing order. An empty pattern matches at every position
`0..len(text)`.

```python
def naive_search(text: str, pattern: str) -> list[int]: ...
```

## Complexity target

- Time: `O((n - m + 1) * m)`.
