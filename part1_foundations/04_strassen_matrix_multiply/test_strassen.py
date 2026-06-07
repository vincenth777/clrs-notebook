import random

from clrs_test_utils import load_solution

strassen = load_solution(__file__, "strassen").strassen


def naive(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            for j in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C


def test_1x1():
    assert strassen([[3]], [[4]]) == [[12]]


def test_2x2():
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    assert strassen(A, B) == naive(A, B)


def test_identity():
    I = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    A = [[random.randint(0, 9) for _ in range(4)] for _ in range(4)]
    assert strassen(A, I) == A


def test_random_powers_of_two():
    rng = random.Random(3)
    for n in (1, 2, 4, 8):
        A = [[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)]
        B = [[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)]
        assert strassen(A, B) == naive(A, B)
