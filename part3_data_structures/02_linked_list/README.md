# Doubly Linked List

CLRS Chapter 10. A doubly linked list (a sentinel/circular version is a nice
optimization, but not required).

## Task

In `linked_list.py` implement `DoublyLinkedList`:
- `insert_front(key)` — prepend a node.
- `append(key)` — add to the tail.
- `search(key) -> bool` — True if present.
- `delete(key) -> bool` — remove the first node with `key`; return whether it
  was found.
- `to_list() -> list` — elements from head to tail.
- `__len__()`

## Complexity target

- `insert_front`, `append`: `O(1)`.
- `search`, `delete`: `O(n)`.
