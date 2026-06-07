import random

from clrs_test_utils import load_solution

BTree = load_solution(__file__, "btree").BTree


def check_invariants(tree):
    t = tree.t
    root = tree.root
    depths = set()

    def walk(node, depth, is_root):
        # key count bounds
        assert len(node.keys) <= 2 * t - 1
        if not is_root:
            assert len(node.keys) >= t - 1
        # sorted keys
        assert node.keys == sorted(node.keys)
        if node.leaf:
            depths.add(depth)
        else:
            assert len(node.children) == len(node.keys) + 1
            for c in node.children:
                walk(c, depth + 1, False)

    walk(root, 0, True)
    assert len(depths) == 1, "all leaves must be at the same depth"


def test_traverse_sorted_and_valid():
    tree = BTree(3)
    data = list(range(50))
    random.Random(24).shuffle(data)
    for x in data:
        tree.insert(x)
        check_invariants(tree)
    assert tree.traverse() == sorted(data)


def test_search():
    tree = BTree(2)
    for x in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(x)
    assert tree.search(6)
    assert tree.search(17)
    assert not tree.search(99)


def test_random_stress():
    rng = random.Random(25)
    for t in (2, 3, 4):
        tree = BTree(t)
        model = set()
        data = [rng.randint(0, 200) for _ in range(300)]
        for x in data:
            tree.insert(x)
            model.add(x)
        check_invariants(tree)
        assert tree.traverse() == sorted(data)
        for q in range(200):
            assert tree.search(q) == (q in model)
