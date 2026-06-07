import random

import pytest

from clrs_test_utils import load_solution

HashTable = load_solution(__file__, "hash_table").HashTable


def test_put_get_update():
    h = HashTable()
    h.put("a", 1)
    h.put("b", 2)
    assert h.get("a") == 1
    assert h.get("b") == 2
    h.put("a", 99)
    assert h.get("a") == 99
    assert len(h) == 2


def test_missing_key():
    h = HashTable()
    with pytest.raises(KeyError):
        h.get("nope")
    with pytest.raises(KeyError):
        h.delete("nope")
    assert not h.contains("nope")


def test_delete():
    h = HashTable()
    h.put(1, "one")
    assert h.contains(1)
    h.delete(1)
    assert not h.contains(1)
    assert len(h) == 0


def test_against_dict_model():
    rng = random.Random(13)
    h = HashTable()
    model = {}
    for _ in range(5000):
        key = rng.randint(0, 50)
        op = rng.random()
        if op < 0.5:
            val = rng.randint(0, 1000)
            h.put(key, val)
            model[key] = val
        elif op < 0.7:
            if key in model:
                h.delete(key)
                del model[key]
        else:
            assert h.contains(key) == (key in model)
            if key in model:
                assert h.get(key) == model[key]
        assert len(h) == len(model)
