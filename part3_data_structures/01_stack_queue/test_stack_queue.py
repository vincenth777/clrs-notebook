import random

import pytest

from clrs_test_utils import load_solution

mod = load_solution(__file__, "stack_queue")
Stack = mod.Stack
Queue = mod.Queue


def test_stack_lifo():
    s = Stack()
    assert s.is_empty()
    for x in [1, 2, 3]:
        s.push(x)
    assert len(s) == 3
    assert s.peek() == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()


def test_stack_empty_errors():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_queue_fifo():
    q = Queue()
    assert q.is_empty()
    for x in [1, 2, 3]:
        q.enqueue(x)
    assert len(q) == 3
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    assert q.is_empty()


def test_queue_empty_error():
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()


def test_queue_against_model():
    rng = random.Random(11)
    q = Queue()
    model = []
    for _ in range(2000):
        if model and rng.random() < 0.5:
            assert q.dequeue() == model.pop(0)
        else:
            v = rng.randint(0, 100)
            q.enqueue(v)
            model.append(v)
        assert len(q) == len(model)
