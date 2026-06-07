# Optimal Binary Search Tree (Dynamic Programming)

CLRS Chapter 14 (15 in 3rd ed.). Given access probabilities, build the BST that
minimizes expected search cost.

## Task

Implement `optimal_bst(p, q)` in `optimal_bst.py`.
- `p` has length `n`: `p[i]` is the probability of searching for key `k_{i+1}`.
- `q` has length `n + 1`: `q[i]` is the probability of a search landing in the
  dummy gap `d_i` (a miss between keys).

Return the **minimum expected search cost**, where a node at depth `d` (root has
depth `0`) contributes `(d + 1) * probability`.

```python
def optimal_bst(p: list[float], q: list[float]) -> float: ...
```

## Complexity target

- Time: `O(n^3)` (or `O(n^2)` with Knuth's optimization). Space: `O(n^2)`.
