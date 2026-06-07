"""Reference solution: Strassen's algorithm."""


def _add(X, Y):
    return [[X[i][j] + Y[i][j] for j in range(len(X))] for i in range(len(X))]


def _sub(X, Y):
    return [[X[i][j] - Y[i][j] for j in range(len(X))] for i in range(len(X))]


def _split(M):
    n = len(M)
    h = n // 2
    a11 = [row[:h] for row in M[:h]]
    a12 = [row[h:] for row in M[:h]]
    a21 = [row[:h] for row in M[h:]]
    a22 = [row[h:] for row in M[h:]]
    return a11, a12, a21, a22


def strassen(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    a11, a12, a21, a22 = _split(A)
    b11, b12, b21, b22 = _split(B)

    m1 = strassen(_add(a11, a22), _add(b11, b22))
    m2 = strassen(_add(a21, a22), b11)
    m3 = strassen(a11, _sub(b12, b22))
    m4 = strassen(a22, _sub(b21, b11))
    m5 = strassen(_add(a11, a12), b22)
    m6 = strassen(_sub(a21, a11), _add(b11, b12))
    m7 = strassen(_sub(a12, a22), _add(b21, b22))

    c11 = _add(_sub(_add(m1, m4), m5), m7)
    c12 = _add(m3, m5)
    c21 = _add(m2, m4)
    c22 = _add(_sub(_add(m1, m3), m2), m6)

    h = n // 2
    C = [[0] * n for _ in range(n)]
    for i in range(h):
        for j in range(h):
            C[i][j] = c11[i][j]
            C[i][j + h] = c12[i][j]
            C[i + h][j] = c21[i][j]
            C[i + h][j + h] = c22[i][j]
    return C
