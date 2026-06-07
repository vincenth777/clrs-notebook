# Order-Statistic Tree

CLRS Chapter 14. A BST **augmented with subtree sizes** so you can answer
"what's the i-th smallest?" and "how many keys are smaller than k?" in
`O(h)`.

CLRS augments a red-black tree; here you only need to maintain a `size` field on
each node (balancing is not required for the tests, but the augmentation logic
is identical).

## Task

In `order_statistic_tree.py` implement `OSTree` (duplicates allowed):
- `insert(key)`
- `delete(key) -> bool`
- `select(i) -> key` — the `i`-th smallest key, **1-indexed** (`OS-SELECT`).
- `rank(key) -> int` — the number of stored keys **strictly less than** `key`
  (a key-based variant of `OS-RANK`).
- `__len__()`

## Complexity target

- `select`, `rank`, `insert`, `delete`: `O(h)`.
