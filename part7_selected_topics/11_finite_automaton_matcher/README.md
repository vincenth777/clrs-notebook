# Finite-Automaton String Matcher

CLRS Chapter 32. Precompute a DFA over the pattern, then scan the text in one
pass.

## Task

Implement `fa_search(text, pattern)` in `finite_automaton_matcher.py`. Return all
0-based start indices where `pattern` occurs in `text`, in increasing order.
Build the transition function `delta[state][char]` for states `0..m`, then run
the automaton over the text; every time it reaches the accepting state `m`,
record a match. An empty pattern matches at every position.

```python
def fa_search(text: str, pattern: str) -> list[int]: ...
```

## Complexity target

- Preprocessing `O(m * |alphabet|)`, matching `O(n)`.
