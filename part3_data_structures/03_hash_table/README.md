# Hash Table (Chaining)

CLRS Chapter 11. A hash table resolving collisions by chaining.

## Task

In `hash_table.py` implement `HashTable` (a key→value map):
- `put(key, value)` — insert or update.
- `get(key)` — return the value, or raise `KeyError` if absent.
- `delete(key)` — remove; raise `KeyError` if absent.
- `contains(key) -> bool`
- `__len__()`

Use **chaining** (each bucket holds a list of entries). Resizing when the load
factor grows is encouraged but not required. Keys are hashable Python objects;
you may use the built-in `hash()`.

## Complexity target

- `put`, `get`, `delete`: `O(1)` expected.
