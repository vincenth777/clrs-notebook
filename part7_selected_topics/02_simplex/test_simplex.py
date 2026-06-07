import itertools
import random

from clrs_test_utils import load_solution

simplex = load_solution(__file__, "simplex").simplex


def solve_linear(M, rhs):
    """Gaussian elimination; return solution or None if singular."""
    n = len(M)
    aug = [list(map(float, M[i])) + [float(rhs[i])] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot][col]) < 1e-9:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [v / p for v in aug[col]]
        for r in range(n):
            if r != col and abs(aug[r][col]) > 1e-12:
                f = aug[r][col]
                aug[r] = [aug[r][k] - f * aug[col][k] for k in range(n + 1)]
    return [aug[i][n] for i in range(n)]


def brute_optimum(c, A, b):
    n = len(c)
    m = len(A)
    # constraints: A x <= b, and -x_i <= 0
    rows = [list(A[i]) for i in range(m)]
    rhs = [b[i] for i in range(m)]
    for i in range(n):
        rows.append([-1.0 if k == i else 0.0 for k in range(n)])
        rhs.append(0.0)
    best = None
    for combo in itertools.combinations(range(len(rows)), n):
        M = [rows[i] for i in combo]
        r = [rhs[i] for i in combo]
        sol = solve_linear(M, r)
        if sol is None:
            continue
        # feasibility
        if any(sol[i] < -1e-6 for i in range(n)):
            continue
        ok = True
        for i in range(len(rows)):
            if sum(rows[i][k] * sol[k] for k in range(n)) > rhs[i] + 1e-6:
                ok = False
                break
        if not ok:
            continue
        val = sum(c[k] * sol[k] for k in range(n))
        if best is None or val > best:
            best = val
    return best


def test_classic():
    c = [3, 5]
    A = [[1, 0], [0, 2], [3, 2]]
    b = [4, 12, 18]
    value, x = simplex(c, A, b)
    assert abs(value - 36) < 1e-6
    assert abs(x[0] - 2) < 1e-6 and abs(x[1] - 6) < 1e-6


def test_unbounded():
    import pytest

    with pytest.raises(ValueError):
        simplex([1, 1], [[-1, 1]], [1])


def test_random_small():
    rng = random.Random(69)
    for _ in range(150):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        c = [rng.randint(-3, 5) for _ in range(n)]
        A = [[rng.randint(0, 4) for _ in range(n)] for _ in range(m)]
        b = [rng.randint(0, 12) for _ in range(m)]
        # bound every variable to keep the LP bounded
        for i in range(n):
            A.append([1 if k == i else 0 for k in range(n)])
            b.append(10)
        value, x = simplex(c, A, b)
        assert len(x) == n
        assert all(v >= -1e-6 for v in x)
        for i in range(len(A)):
            assert sum(A[i][k] * x[k] for k in range(n)) <= b[i] + 1e-6
        expected = brute_optimum(c, A, b)
        assert abs(value - expected) < 1e-5
