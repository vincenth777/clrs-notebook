# Union-Find (Disjoint Set)

CLRS Chapter 19 (21 in 3rd ed.). Maintain disjoint sets with near-constant-time
`find` and `union`.

## Task

In `union_find.py` implement `DisjointSet`:
- `make_set(x)` — create a singleton set for `x` (idempotent is fine).
- `find(x)` — return the representative of `x`'s set.
- `union(x, y)` — merge the sets containing `x` and `y`.
- `connected(x, y) -> bool` — whether `x` and `y` are in the same set.
- `count() -> int` — number of disjoint sets.

Use **union by rank (or size)** and **path compression**.

## Complexity target

- `find`, `union`: `O(alpha(n))` amortized (inverse Ackermann).
