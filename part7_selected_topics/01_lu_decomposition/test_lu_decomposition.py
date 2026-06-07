import random

from clrs_test_utils import load_solution

lu_decomposition = load_solution(__file__, "lu_decomposition").lu_decomposition


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def check(A):
    n = len(A)
    L, U = lu_decomposition(A)
    for i in range(n):
        assert abs(L[i][i] - 1.0) < 1e-9
        for j in range(n):
            if i < j:
                assert abs(L[i][j]) < 1e-9
            if i > j:
                assert abs(U[i][j]) < 1e-9
    product = matmul(L, U)
    for i in range(n):
        for j in range(n):
            assert abs(product[i][j] - A[i][j]) < 1e-6


def test_clrs_example():
    A = [[2, 3, 1, 5], [6, 13, 5, 19], [2, 19, 10, 23], [4, 10, 11, 31]]
    check(A)


def test_random_diagonally_dominant():
    rng = random.Random(67)
    for _ in range(200):
        n = rng.randint(1, 6)
        A = [[rng.uniform(-5, 5) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            A[i][i] += sum(abs(A[i][j]) for j in range(n)) + 1  # ensure non-zero pivots
        check(A)
