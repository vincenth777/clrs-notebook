import random

from clrs_test_utils import load_solution

DisjointSet = load_solution(__file__, "union_find").DisjointSet


def test_basic():
    ds = DisjointSet()
    for x in range(5):
        ds.make_set(x)
    assert ds.count() == 5
    ds.union(0, 1)
    ds.union(2, 3)
    assert ds.connected(0, 1)
    assert ds.connected(2, 3)
    assert not ds.connected(0, 2)
    assert ds.count() == 3
    ds.union(1, 2)
    assert ds.connected(0, 3)
    assert ds.count() == 2


def test_idempotent_union():
    ds = DisjointSet()
    ds.union(1, 2)
    ds.union(1, 2)
    assert ds.count() == 1


def test_against_model():
    rng = random.Random(23)
    ds = DisjointSet()
    n = 30
    for x in range(n):
        ds.make_set(x)
    # naive model: group ids
    group = list(range(n))
    for _ in range(3000):
        a, b = rng.randrange(n), rng.randrange(n)
        if rng.random() < 0.5:
            ds.union(a, b)
            ga, gb = group[a], group[b]
            if ga != gb:
                for i in range(n):
                    if group[i] == gb:
                        group[i] = ga
        else:
            assert ds.connected(a, b) == (group[a] == group[b])
    assert ds.count() == len(set(group))
