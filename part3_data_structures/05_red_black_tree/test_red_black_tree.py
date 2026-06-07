import random

from clrs_test_utils import load_solution

RBTree = load_solution(__file__, "red_black_tree").RBTree


def check_rb_properties(t):
    nil = t.nil
    assert nil.color == "BLACK"
    if t.root is nil:
        return
    assert t.root.color == "BLACK", "root must be black"

    def black_height(node):
        if node is nil:
            return 1
        # BST property
        if node.left is not nil:
            assert node.left.key <= node.key
        if node.right is not nil:
            assert node.right.key >= node.key
        # no red-red
        if node.color == "RED":
            assert node.left.color == "BLACK"
            assert node.right.color == "BLACK"
        lh = black_height(node.left)
        rh = black_height(node.right)
        assert lh == rh, "unequal black heights"
        return lh + (1 if node.color == "BLACK" else 0)

    black_height(t.root)


def test_inorder_sorted_and_balanced():
    t = RBTree()
    data = [5, 3, 8, 1, 4, 7, 9, 2, 6, 0]
    for x in data:
        t.insert(x)
        check_rb_properties(t)
    assert t.inorder() == sorted(data)
    assert len(t) == len(data)


def test_search_delete():
    t = RBTree()
    for x in range(20):
        t.insert(x)
    assert t.search(10)
    assert not t.search(100)
    assert t.delete(10)
    check_rb_properties(t)
    assert not t.search(10)
    assert not t.delete(10)
    assert t.inorder() == [x for x in range(20) if x != 10]


def test_stress_against_model():
    rng = random.Random(15)
    t = RBTree()
    model = []
    for _ in range(2000):
        v = rng.randint(0, 50)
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
        check_rb_properties(t)
        assert t.inorder() == sorted(model)
        assert len(t) == len(model)
