# van Emde Boas Tree

CLRS Chapter 20. A data structure over a fixed integer universe `{0, ..., u-1}`
supporting predecessor/successor queries in `O(log log u)` time.

## Task

In `van_emde_boas.py` implement `VanEmdeBoasTree(u)` where `u` is a power of two
(`>= 2`). Store a set of integers in `[0, u)`:
- `insert(x)`
- `delete(x)`
- `member(x) -> bool`
- `minimum() -> int` — raise `IndexError` if empty.
- `maximum() -> int` — raise `IndexError` if empty.
- `successor(x) -> int | None` — smallest stored value `> x`, or `None`.
- `predecessor(x) -> int | None` — largest stored value `< x`, or `None`.

Implement the recursive structure: a `summary` vEB over cluster indices plus
`sqrt(u)` cluster vEBs, with the `min`/`max` stored directly in each node (so the
minimum is not stored recursively).

## Complexity target

- All operations: `O(log log u)`.
