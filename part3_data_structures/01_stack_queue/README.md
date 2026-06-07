# Stack and Queue

CLRS Chapter 10. Elementary LIFO and FIFO structures.

## Task

In `stack_queue.py` implement two classes:

`Stack` (LIFO):
- `push(x)`
- `pop() -> x` (raise `IndexError` if empty)
- `peek() -> x` (raise `IndexError` if empty)
- `is_empty() -> bool`
- `__len__()`

`Queue` (FIFO):
- `enqueue(x)`
- `dequeue() -> x` (raise `IndexError` if empty)
- `is_empty() -> bool`
- `__len__()`

## Complexity target

- All operations `O(1)` (amortized for the queue is fine).
