"""Reference solution: matrix-chain order DP."""


def matrix_chain_order(dims):
    n = len(dims) - 1
    if n <= 1:
        return 0
    m = [[0] * (n + 1) for _ in range(n + 1)]
    for chain_len in range(2, n + 1):
        for i in range(1, n - chain_len + 2):
            j = i + chain_len - 1
            m[i][j] = float("inf")
            for k in range(i, j):
                cost = m[i][k] + m[k + 1][j] + dims[i - 1] * dims[k] * dims[j]
                if cost < m[i][j]:
                    m[i][j] = cost
    return m[1][n]
