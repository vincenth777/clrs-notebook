# Greedy Set Cover

CLRS Chapter 35. A greedy `(ln n + 1)`-approximation for the set-cover problem.

## Task

Implement `greedy_set_cover(universe, subsets)` in `set_cover_approx.py`.
`universe` is an iterable of elements to cover; `subsets` is a list of sets whose
union is the whole universe. Return a list of **indices** into `subsets` whose
union covers the universe, chosen greedily (each step pick the subset covering
the most still-uncovered elements).

```python
def greedy_set_cover(universe, subsets: list[set]) -> list[int]: ...
```

## Complexity target

- Approximation ratio: `H(n) = ln n + O(1)`.
