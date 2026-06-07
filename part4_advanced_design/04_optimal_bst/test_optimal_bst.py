import random

from clrs_test_utils import load_solution

optimal_bst = load_solution(__file__, "optimal_bst").optimal_bst


def gen_trees(i, j):
    if i > j:
        yield None
        return
    for r in range(i, j + 1):
        for left in gen_trees(i, r - 1):
            for right in gen_trees(r + 1, j):
                yield (r, left, right)


def brute(p, q):
    n = len(p)

    def cost(tree, depth, i, j):
        if tree is None:
            return (depth + 1) * q[i - 1]
        r, left, right = tree
        total = (depth + 1) * p[r - 1]
        total += cost(left, depth + 1, i, r - 1)
        total += cost(right, depth + 1, r + 1, j)
        return total

    return min(cost(t, 0, 1, n) for t in gen_trees(1, n))


def test_clrs_example():
    p = [0.15, 0.10, 0.05, 0.10, 0.20]
    q = [0.05, 0.10, 0.05, 0.05, 0.05, 0.10]
    assert abs(optimal_bst(p, q) - 2.75) < 1e-9


def test_no_keys():
    assert abs(optimal_bst([], [1.0]) - 1.0) < 1e-9


def test_random():
    rng = random.Random(20)
    for _ in range(60):
        n = rng.randint(0, 5)
        p = [round(rng.uniform(0.01, 1.0), 3) for _ in range(n)]
        q = [round(rng.uniform(0.01, 1.0), 3) for _ in range(n + 1)]
        assert abs(optimal_bst(p, q) - brute(p, q)) < 1e-9
