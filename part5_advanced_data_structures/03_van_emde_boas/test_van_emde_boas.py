import random

import pytest

from clrs_test_utils import load_solution

VanEmdeBoasTree = load_solution(__file__, "van_emde_boas").VanEmdeBoasTree


def model_successor(s, x):
    nxt = [v for v in s if v > x]
    return min(nxt) if nxt else None


def model_predecessor(s, x):
    prv = [v for v in s if v < x]
    return max(prv) if prv else None


def test_basic():
    t = VanEmdeBoasTree(16)
    for x in [2, 3, 4, 5, 7, 14, 15]:
        t.insert(x)
    assert t.minimum() == 2
    assert t.maximum() == 15
    assert t.member(7)
    assert not t.member(8)
    assert t.successor(5) == 7
    assert t.successor(7) == 14
    assert t.successor(15) is None
    assert t.predecessor(7) == 5
    assert t.predecessor(2) is None


def test_empty():
    t = VanEmdeBoasTree(8)
    with pytest.raises(IndexError):
        t.minimum()
    with pytest.raises(IndexError):
        t.maximum()
    assert t.successor(3) is None
    assert t.predecessor(3) is None


def test_delete():
    t = VanEmdeBoasTree(16)
    for x in [1, 2, 3, 9, 10]:
        t.insert(x)
    t.delete(2)
    assert not t.member(2)
    assert t.successor(1) == 3
    t.delete(1)
    assert t.minimum() == 3


def test_stress():
    rng = random.Random(27)
    u = 1 << 8
    t = VanEmdeBoasTree(u)
    model = set()
    for _ in range(5000):
        x = rng.randrange(u)
        op = rng.random()
        if op < 0.45:
            t.insert(x)
            model.add(x)
        elif op < 0.65:
            t.delete(x)
            model.discard(x)
        elif op < 0.8:
            assert t.member(x) == (x in model)
        elif op < 0.9:
            assert t.successor(x) == model_successor(model, x)
        else:
            assert t.predecessor(x) == model_predecessor(model, x)
        if model:
            assert t.minimum() == min(model)
            assert t.maximum() == max(model)
