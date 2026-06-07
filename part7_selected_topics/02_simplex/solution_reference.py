"""Reference solution: tableau simplex with Bland's rule."""

_EPS = 1e-9


def simplex(c, A, b):
    m = len(A)
    n = len(c)
    total = n + m

    # Build the tableau: m constraint rows + 1 objective row.
    T = []
    for i in range(m):
        row = [float(x) for x in A[i]]
        row += [1.0 if k == i else 0.0 for k in range(m)]
        row.append(float(b[i]))
        T.append(row)
    obj = [-float(cj) for cj in c] + [0.0] * m + [0.0]
    T.append(obj)

    basis = [n + i for i in range(m)]

    while True:
        # Entering variable: smallest index with negative reduced cost (Bland).
        col = -1
        for j in range(total):
            if T[m][j] < -_EPS:
                col = j
                break
        if col == -1:
            break

        # Leaving variable: min ratio, ties broken by smallest basis index.
        best = None  # (ratio, basis_index, row)
        for i in range(m):
            if T[i][col] > _EPS:
                ratio = T[i][-1] / T[i][col]
                cand = (ratio, basis[i], i)
                if best is None:
                    best = cand
                elif cand[0] < best[0] - _EPS:
                    best = cand
                elif abs(cand[0] - best[0]) <= _EPS and cand[1] < best[1]:
                    best = cand
        if best is None:
            raise ValueError("linear program is unbounded")

        leaving = best[2]
        pivot = T[leaving][col]
        T[leaving] = [v / pivot for v in T[leaving]]
        for i in range(m + 1):
            if i != leaving and abs(T[i][col]) > _EPS:
                factor = T[i][col]
                T[i] = [T[i][k] - factor * T[leaving][k] for k in range(total + 1)]
        basis[leaving] = col

    x = [0.0] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][-1]
    return T[m][-1], x
