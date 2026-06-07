import random

import pytest

from clrs_test_utils import load_solution

OSTree = load_solution(__file__, "order_statistic_tree").OSTree


def test_select_and_rank():
    t = OSTree()
    data = [5, 3, 8, 1, 4, 7, 9, 2, 6]
    for x in data:
        t.insert(x)
    s = sorted(data)
    for i in range(1, len(data) + 1):
        assert t.select(i) == s[i - 1]
    assert t.rank(1) == 0
    assert t.rank(5) == 4
    assert t.rank(10) == 9


def test_select_out_of_range():
    t = OSTree()
    t.insert(1)
    with pytest.raises(IndexError):
        t.select(0)
    with pytest.raises(IndexError):
        t.select(2)


def test_stress_against_model():
    rng = random.Random(16)
    t = OSTree()
    model = []
    for _ in range(2500):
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
        s = sorted(model)
        assert len(t) == len(model)
        if model:
            i = rng.randint(1, len(model))
            assert t.select(i) == s[i - 1]
        k = rng.randint(0, 41)
        assert t.rank(k) == sum(1 for x in model if x < k)
