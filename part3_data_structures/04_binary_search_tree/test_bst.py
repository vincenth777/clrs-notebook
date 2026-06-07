import random

import pytest

from clrs_test_utils import load_solution

BST = load_solution(__file__, "bst").BST


def test_inorder_sorted():
    t = BST()
    for x in [5, 3, 8, 1, 4, 7, 9, 2, 6]:
        t.insert(x)
    assert t.inorder() == sorted([5, 3, 8, 1, 4, 7, 9, 2, 6])
    assert t.minimum() == 1
    assert t.maximum() == 9
    assert len(t) == 9


def test_search_delete():
    t = BST()
    for x in [5, 3, 8, 1, 4]:
        t.insert(x)
    assert t.search(4)
    assert not t.search(99)
    assert t.delete(3)
    assert t.inorder() == [1, 4, 5, 8]
    assert not t.delete(3)


def test_empty_min_max():
    t = BST()
    with pytest.raises(IndexError):
        t.minimum()
    with pytest.raises(IndexError):
        t.maximum()


def test_against_model():
    rng = random.Random(14)
    t = BST()
    model = []
    for _ in range(3000):
        v = rng.randint(0, 40)
        if rng.random() < 0.6:
            t.insert(v)
            model.append(v)
        else:
            found = t.delete(v)
            if v in model:
                model.remove(v)
                assert found
            else:
                assert not found
        assert t.inorder() == sorted(model)
        assert len(t) == len(model)
