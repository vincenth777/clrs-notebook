import random

import pytest

from clrs_test_utils import load_solution

FibonacciHeap = load_solution(__file__, "fibonacci_heap").FibonacciHeap


def test_insert_extract_sorted():
    h = FibonacciHeap()
    data = [5, 3, 8, 1, 9, 2, 7]
    for x in data:
        h.insert(x)
    assert len(h) == len(data)
    assert h.minimum() == 1
    out = [h.extract_min() for _ in range(len(data))]
    assert out == sorted(data)
    assert h.is_empty()


def test_empty_errors():
    h = FibonacciHeap()
    assert h.is_empty()
    with pytest.raises(IndexError):
        h.minimum()
    with pytest.raises(IndexError):
        h.extract_min()


def test_decrease_key():
    h = FibonacciHeap()
    nodes = {x: h.insert(x) for x in [10, 20, 30, 40, 50]}
    h.decrease_key(nodes[40], 5)
    assert h.minimum() == 5
    assert h.extract_min() == 5
    assert h.extract_min() == 10


def test_decrease_key_invalid():
    h = FibonacciHeap()
    n = h.insert(10)
    with pytest.raises(ValueError):
        h.decrease_key(n, 20)


def test_stress_priority_queue():
    rng = random.Random(26)
    h = FibonacciHeap()
    model = []  # list of current keys
    handles = []  # (node, key)
    for _ in range(3000):
        op = rng.random()
        if op < 0.5 or not model:
            k = rng.randint(0, 1000)
            node = h.insert(k)
            handles.append([node, k])
            model.append(k)
        elif op < 0.7 and handles:
            i = rng.randrange(len(handles))
            node, key = handles[i]
            new_key = key - rng.randint(0, 500)
            if new_key <= key:
                h.decrease_key(node, new_key)
                model.remove(key)
                model.append(new_key)
                handles[i][1] = new_key
        else:
            expected = min(model)
            got = h.extract_min()
            assert got == expected
            model.remove(expected)
            for j, (_, key) in enumerate(handles):
                if key == expected:
                    handles.pop(j)
                    break
        assert len(h) == len(model)
    out = []
    while not h.is_empty():
        out.append(h.extract_min())
    assert out == sorted(model)
