# Binary Search Tree

CLRS Chapter 12. An (unbalanced) BST.

## Task

In `bst.py` implement `BST` (a multiset of comparable keys is fine; duplicates
go to the right subtree):
- `insert(key)`
- `search(key) -> bool`
- `delete(key) -> bool` — remove one occurrence; return whether found. Use the
  standard transplant/successor deletion.
- `minimum()` / `maximum()` — raise `IndexError` if empty.
- `inorder() -> list` — keys in sorted order.
- `__len__()`

## Complexity target

- All operations `O(h)` where `h` is the height (`O(log n)` if balanced).
