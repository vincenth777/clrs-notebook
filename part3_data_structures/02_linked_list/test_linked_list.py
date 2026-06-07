import random

from clrs_test_utils import load_solution

DoublyLinkedList = load_solution(__file__, "linked_list").DoublyLinkedList


def test_insert_front_order():
    ll = DoublyLinkedList()
    for x in [1, 2, 3]:
        ll.insert_front(x)
    assert ll.to_list() == [3, 2, 1]
    assert len(ll) == 3


def test_append_order():
    ll = DoublyLinkedList()
    for x in [1, 2, 3]:
        ll.append(x)
    assert ll.to_list() == [1, 2, 3]


def test_search_and_delete():
    ll = DoublyLinkedList()
    for x in [4, 5, 6]:
        ll.append(x)
    assert ll.search(5)
    assert not ll.search(99)
    assert ll.delete(5)
    assert ll.to_list() == [4, 6]
    assert not ll.delete(5)
    assert ll.delete(4)
    assert ll.delete(6)
    assert ll.to_list() == []
    assert len(ll) == 0


def test_against_model():
    rng = random.Random(12)
    ll = DoublyLinkedList()
    model = []
    for _ in range(2000):
        op = rng.random()
        v = rng.randint(0, 20)
        if op < 0.4:
            ll.append(v)
            model.append(v)
        elif op < 0.7:
            ll.insert_front(v)
            model.insert(0, v)
        else:
            found = ll.delete(v)
            if v in model:
                model.remove(v)
                assert found
            else:
                assert not found
        assert ll.to_list() == model
        assert len(ll) == len(model)
