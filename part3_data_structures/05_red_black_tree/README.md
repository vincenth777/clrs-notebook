# Red-Black Tree

CLRS Chapter 13. A self-balancing BST guaranteeing `O(log n)` height.

## Task

In `red_black_tree.py` implement `RBTree`:
- `insert(key)`
- `search(key) -> bool`
- `delete(key) -> bool` — remove one occurrence; return whether found.
- `inorder() -> list`
- `__len__()`

Maintain the five red-black properties via rotations and the
insert/delete fixups. To let the tests verify balance, your tree must expose:
- `self.root` and `self.nil` (the black sentinel leaf),
- nodes with attributes `key`, `left`, `right`, `parent`, and `color`,
- `color` being the string `"RED"` or `"BLACK"`.

## Red-black properties (the lesson)

1. Every node is red or black.
2. The root is black.
3. Every leaf (`nil`) is black.
4. A red node's children are both black (no two reds in a row).
5. Every path from a node to its descendant leaves has the same number of
   black nodes.

## Complexity target

- `insert`, `search`, `delete`: `O(log n)` worst case.
