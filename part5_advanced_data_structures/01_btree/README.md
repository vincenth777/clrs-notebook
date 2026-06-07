# B-Tree

CLRS Chapter 18. A balanced search tree for large branching factors (think
disk-backed indexes).

## Task

In `btree.py` implement `BTree(t)` where `t >= 2` is the **minimum degree**:
- `insert(key)`
- `search(key) -> bool`
- `traverse() -> list` — all keys in sorted order.

Use the CLRS approach: split a full child (`2t - 1` keys) *before* descending
into it during insertion, so you never recurse into a full node.

To let the tests check the B-tree invariants, expose `self.root`, and give each
node attributes `keys` (a sorted list), `children` (a list), and `leaf` (bool).

## B-tree properties (the lesson)

- Every node has at most `2t - 1` keys; every non-root node has at least
  `t - 1` keys.
- An internal node with `k` keys has `k + 1` children.
- All leaves are at the same depth.

## Complexity target

- `search`, `insert`: `O(t log_t n)`.
